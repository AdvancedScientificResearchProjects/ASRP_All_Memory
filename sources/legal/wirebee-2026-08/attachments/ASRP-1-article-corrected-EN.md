# How a Call Works in Programmable Telephony: Inbound, Outbound, Leg A, and Leg B

![Technical diagram of one call: two sides, telephony layer, voice path, and backend events.](images/cover/original.png)

When someone says "call", they usually describe one continuous experience: dial a number, hear ringing, wait for an answer, talk, and end the conversation.

This article is about the anatomy of a single call. No deep dive into PBX queues, realtime UI, claim flow, or Voice AI.

Only the foundation: what happens when a call enters the system, how the system calls onward, why Leg A and Leg B appear, how they are bridged, and which facts the backend needs to store.

I use Jambonz as a concrete example of a CPaaS/SIP application layer. In a [separate article about Jambonz and Voice AI](https://github.com/Kapustin2000/Kapustin2000/blob/master/publications/technical-articles/jambonz-voice-ai/README.md), I covered the broader path: PSTN/SIP trunk -> Jambonz -> backend -> AI/LLM. Here the focus is different: how the backend models a single production call.

> A quick note on terms: SIP (Session Initiation Protocol) is a signaling protocol that helps the telephony layer establish, modify, and end a call: who is calling whom, where the call should be routed, when a party answered, or when a session ended. CPaaS (Communications Platform as a Service) is the layer that turns telephony into an API: it receives inbound calls, invokes backend webhooks, and executes commands such as `say`, `gather`, `dial`, and `hangup`. Jambonz is an example of such a voice platform.

## Imagine Internal Product Telephony

An incoming call arrives at a public number — an `inbound call`. The backend receives it through the telephony layer and can perform several actions before connecting the caller to a person: play IVR, ask the caller to press a digit, listen to a short phrase, analyze it with AI, or simply choose a route based on the number and product settings.

After that, the backend initiates a second call — an `outbound call`: for example to an operator, PBX, SIP endpoint, or external number. When the second party answers, the telephony layer connects the inbound and outbound sides into one conversation.

At the product level, we want to keep track of these calls: what is active now, who is calling, where we are forwarding the call, whether it was answered, how long the conversation lasted, and why it ended.

> Important point: for the user, this is one conversation. For the backend, it is at least two calls. The first one enters our system. The second one is created by our system when we call the selected destination.

So first we need to separate inbound call and outbound call, and only then talk about Leg A, Leg B, bridge, and the state model.

## Inbound Call

An inbound call is a call that enters your system:

```text
caller -> public phone number -> SIP trunk / carrier -> Jambonz / CPaaS -> backend
```

For the caller, this is simply a call to the company number. For the backend, this is the moment when it needs to create a local call record: Jambonz sends a webhook to our backend saying that a call is being initiated, the backend creates a new record, for example in the `calls` table, and assigns it a unique `callId` inside our system.

At this stage, the backend does not yet need to know who will answer. It only knows the caller, dialed number, selected phone config, and the next actions for the provider.

This first part of the call usually becomes **Leg A**.

## Outbound Call

An outbound call is the second call that the system makes to the selected destination after the route decision.

For example, the backend looked at the number settings, IVR input, or short AI classification result, selected a destination, and asked Jambonz to call onward: an operator, SIP endpoint, PBX, or external number.

An outbound leg can:

- start ringing;
- receive busy;
- receive no answer;
- be answered;
- be transferred;
- end earlier than the inbound leg;
- have a separate provider id.

So it cannot be stored as "the same call became connected": the outbound leg needs its own lifecycle.

This second part of the call usually becomes **Leg B**.

## Leg A and Leg B

Now we can give these two parts short names:

```text
Caller -- Leg A --> Platform -- Leg B --> Destination
```

You can read this diagram like this: the caller is already connected to our platform through Leg A, and the platform creates Leg B to reach the selected destination.

Leg A usually describes the inbound side: `external caller -> platform`.

Leg B usually describes the outbound side: `platform -> operator / SIP endpoint / PBX / external number`.

These legs need to be stored separately because the backend can manage them separately. Each leg can have its own:

- provider call id;
- direction;
- start time;
- answer time;
- end time;
- status events;
- failure reason.

In practice, this can be a single `activeCall` record, but inside it there should be separate fields for Leg A and Leg B. For example, Leg B will not have `answerTime` while the second party has not yet answered.

## Bridge

Bridge is the moment when Leg A and Leg B are connected so the parties can hear each other.

Simplified:

```text
Leg A audio <-> Leg B audio
```

Before the bridge, the caller may hear a greeting, hold music, IVR, or ringing.

After the bridge, the caller and destination talk to each other.

In the basic scenario, the bridge appears after the outbound side answers and the telephony layer connects Leg A to Leg B.

Bridge does not mean the call has just started. The call started earlier, when inbound Leg A appeared.

## Call Control

Programmable telephony differs from ordinary telephony because the backend can control the call through call-control commands.

Typical actions at this level:

- `say` - play text or audio;
- `gather` - collect input from the caller;
- `dial` - call the destination and bridge the parties after answer;
- `transfer` - transfer the call;
- `hangup` - end the call;
- `config` - configure call behavior, for example recording parameters or speech settings.

In Jambonz, this is expressed through JSON verbs that the backend returns directly in the webhook response.

Simplified, you can read it as this dialogue:

```text
Jambonz: "Incoming call happened. What should I do?"
Backend: "Say greeting, then dial this target."
Jambonz: "Done. Here are status events."
```

The same flow can be written more technically:

```text
Jambonz -> Backend: call-initiate webhook
Backend -> Backend: create callId and calls row
Backend -> Jambonz: JSON verbs: say / dial
```

In a typical Jambonz flow, it looks roughly like this:

```ts
app.post('/voice/incoming', async (context) => {
  // Jambonz calls this webhook when the inbound call is just starting.
  const event = context.req.valid('json')

  // Backend creates its own local active call record.
  const callId = newCallId()
  await callRepository.create({
    id: callId,
    numberConfigId: numberConfig.id,
    inboundProviderCallId: event.call_sid,
    inboundDirection: 'inbound',
    inboundStartTime: new Date().toISOString()
  })

  // Backend returns to Jambonz the list of verbs to execute next.
  const verbs = [
    {
      verb: 'say',
      text: 'Thanks for calling. Please hold while we connect you.'
    },
    {
      verb: 'dial',
      actionHook: '/jambonz/dial-end-webhook',
      callerId: event.from,
      target: [
        numberConfig.routeToResourceType === 'sip'
          ? { type: 'sip', sipUri: numberConfig.routeToResource }
          : { type: 'phone', number: numberConfig.routeToResource }
      ]
    }
  ]

  return context.json(verbs, 200)
})
```

In production code, this JSON is usually built through small helpers: for example, `say()` adds the `say` verb, and `addDialVerbs()` adds the `dial` verb with the required `target`. This does not change the model: the backend does not transmit voice itself. It receives an event, updates call state, and responds to Jambonz with JSON instructions for what to do next.

## Start Time, Answer Time, End Time

One of the main mistakes in call modeling is mixing timestamps.

You need at least three different concepts:

```text
startTime  = leg/call attempt exists
answerTime = leg was answered
endTime    = leg/call ended
```

```mermaid
stateDiagram-v2
    [*] --> Created: startTime
    Created --> Ringing
    Ringing --> Answered: answerTime
    Answered --> Bridged
    Bridged --> Completed: endTime
    Ringing --> Failed: busy / no answer
    Ringing --> Abandoned: caller hangup
    Completed --> [*]
    Failed --> [*]
    Abandoned --> [*]
```

For inbound Leg A:

```text
inboundStartTime = provider delivered incoming call
inboundAnswerTime = platform/application answered the inbound leg, if tracked
inboundEndTime   = caller side ended or call was completed
```

For outbound Leg B:

```text
outboundStartTime  = platform started dialing destination
outboundAnswerTime = destination endpoint/system answered
outboundEndTime    = destination leg ended
```

Why does this matter?

If you treat `startTime` as `answerTime`, you will count calls as answered when they have only started ringing.

If you set `answerTime` too early, a missed call becomes an answered call.

If you set `endTime` only on the overall call record, but not on the legs, you will not understand which side ended the call.

A correct model should be able to answer:

- how long the caller waited;
- whether the destination answered;
- how long the conversation lasted;
- who ended the call;
- whether outbound leg was created at all;
- whether the call was abandoned before answer.

## Provider IDs for Leg A and Leg B

Leg A and Leg B are real calls in the telephony layer. When CPaaS creates each of them, each receives its own provider id. In Jambonz this is `call_sid`; another CPaaS may call it differently.

The backend should store these ids separately:

```text
callId = id inside your product
inboundProviderCallId   = provider id for inbound leg
outboundProviderCallId   = provider id for outbound leg
```

`callId` is needed by the UI, database, and call history.

`inboundProviderCallId` and `outboundProviderCallId` are needed to address a specific call in the telephony layer:

- hangup;
- redirect;
- fetch status;
- correlate status webhook.

For example, if you need to end the outbound side, the backend must know exactly `outboundProviderCallId`. If instead you store one abstract `callId`, it quickly becomes unclear what this id represents: a local record, inbound leg, or outbound leg.

## Backend Model in Practice

In a real product, the model often starts with one active call record. This is not a universal production schema, but a simplified form for understanding the anatomy of one ordinary call:

```ts
type CallRecord = {
  id: string
  numberConfigId: number

  currentStatus: 'incoming' | 'routing' | 'ringing' | 'connected' | 'completed' | 'failed'
  status: 'active' | 'completed' | 'missed' | 'failed'

  fromPhoneNumber: string
  toPhoneNumber: string
  transferTo?: string | null

  inboundProviderCallId: string
  inboundStartTime: string
  inboundAnswerTime?: string | null
  inboundEndTime?: string | null
  inboundDirection: 'inbound'

  outboundProviderCallId?: string | null
  outboundStartTime?: string | null
  outboundAnswerTime?: string | null
  outboundEndTime?: string | null
  outboundDirection?: 'outbound' | null

  createdAt: string
  updatedAt: string
}
```

The `phoneNumberConfig` itself usually lives separately. These are the settings of the public number: which number receives the call, where to forward it, and which additional steps are enabled.

```ts
type PhoneNumberConfig = {
  id: number
  destinationNumber: string
  routeToResource: string
  routeToResourceType: 'phone' | 'sip' | 'user'
  configuration: {
    customGreeting?: string
    recordCalls?: boolean
    skipGreeting?: boolean
    enableVoiceAgent?: boolean
  }
}
```

This shape honestly reflects production practice: even in one table, the call needs to be stored as separate groups of fields for Leg A and Leg B.

Later this model can be expanded: who picked up the call, which queue it entered, whether IVR was completed, whether an AI agent was connected, what the completion reason was. But the basic anatomy remains the same: one local call record and separate fields for inbound/outbound legs.

After completion, `calls` can move to `call_history`, so UI and analytics can search completed calls.

## Simple End-to-End Diagram

Let's put everything together.

```mermaid
sequenceDiagram
    autonumber
    participant Caller
    participant Jambonz
    participant Backend
    participant Destination

    Caller->>Jambonz: Dial public number
    Jambonz->>Backend: POST /voice/incoming
    Backend->>Backend: Create calls row
    Backend->>Jambonz: Return JSON verbs
    Jambonz->>Caller: Say / gather / hold
    Jambonz->>Destination: Dial selected destination
    Destination-->>Jambonz: Answer
    Jambonz->>Jambonz: Bridge Leg A and Leg B
    Jambonz->>Backend: Status webhooks
    Caller->>Jambonz: Hangup
    Jambonz->>Backend: Completed event
    Backend->>Backend: Move to call_history
```

In this diagram, the important part is not every detail of status events, but the separation of responsibilities. Jambonz receives the call and executes verbs. The backend creates the local record, chooses the route, and stores state. Destination is where we call with the second leg: an operator, SIP endpoint, PBX, or external number.

## Conclusion

The user perceives a call as one continuous conversation. The backend cannot afford that model.

For the backend, a call starts as an inbound call, then may create an outbound call, and the conversation appears only after the bridge between Leg A and Leg B. Each side has its own timestamps, provider id, and lifecycle, and this is exactly what the state model needs to reflect.

A practical backend model starts with a simple idea: store one local `callId`, but do not mix inbound and outbound sides inside it. Even if this is one `calls` row in the database, it needs separate fields for Leg A and Leg B.

This is the basic anatomy of a production call: inbound call, outbound call, bridge, and an honest state record. All next topics — queues, claim flow, realtime UI, supervisor view, Voice AI, and reconciliation — are built on top of this model.

## Sources

- Related article: [Voice AI Systems Powered by Jambonz](https://github.com/Kapustin2000/Kapustin2000/blob/master/publications/technical-articles/jambonz-voice-ai/README.md).
- Jambonz docs: [Verbs overview](https://docs.jambonz.org/verbs/verbs/overview), [New Call webhook](https://docs.jambonz.org/reference/webhooks/call-hook-get), [Dial verb](https://docs.jambonz.org/verbs/verbs/dial), [Config verb](https://docs.jambonz.org/verbs/verbs/config), [call:status websocket event](https://docs.jambonz.org/reference/websocket-api/call-control/call-status).
- IETF RFCs: [RFC 3261 - SIP](https://www.rfc-editor.org/rfc/rfc3261).
