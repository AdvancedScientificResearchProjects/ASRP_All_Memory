import unittest
from tools.check_osf_pages import violations


class OsfPagesTest(unittest.TestCase):
    def test_registration_claims(self):
        for text in ("m9h6g is the DAAT Crystal protocol v1.3", "m9h6g — протокол DAAT",
                     "Jgt3h is a registration", "Protocol registered on OSF\n(m9h6g)",
                     "Предрегистрация JGT3H", "Протокол m9h6g зарегистрирован",
                     "JGT3H is not a registration. m9h6g is registered."):
            self.assertEqual(list(violations(text)), [1], text)

    def test_corrections(self):
        for text in ("jgt3h is a project, not a registration.", "JGT3H — проект, не регистрация",
                     "m9h6g is an account.\n\nA different registration", "| jgt3h | project |\n| other | registration |"):
            self.assertFalse(list(violations(text)), text)
