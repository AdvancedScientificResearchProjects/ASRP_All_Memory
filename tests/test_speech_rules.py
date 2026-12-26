import re
import unittest
from pathlib import Path
import yaml

ROOT = Path(__file__).resolve().parents[1]
# (rule, must fire, sentence)
CASES = [
    ("company-patent",1,"Патенты ASRP действуют в каждой стране мира."),
    ("company-patent",0,"The ASRP Patents Hub lists 7 applications."),
    ("company-patent",0,"В хабе патентов ASRP 7 заявок."),
    ("company-patent",1,"ASRP patents protect the device."),
    ("company-patent",1,"The company's patent covers it."),
    ("company-patent",0,"Это не патенты ASRP, а заявки."),
    ("company-patent",1,"The ASRP Patents Hub lists the company's patents."),
    ("application-granted",0,"An application is not a granted patent."),
    ("application-granted",1,"This is a granted patent."),
    ("application-granted",0,"The patent was not yet granted."),
    ("application-granted",1,"На устройство выдан патент."),
    ("application-valid",1,"Заявка в каждой стране действительна."),
    ("application-valid",1,"The application is valid."),
    ("application-valid",0,"An application is not valid as a patent."),
    ("clinically-validated",1,"Клинически валидировано в одной стране мира."),
    ("clinically-validated",1,"The device is clinically proven."),
    ("clinically-validated",0,"The device is not clinically proven."),
    ("gov-labs-partnership",0,"What does the school do with its partners?"),
    ("gov-labs-partnership",1,"ASRP works in partnership with DARPA."),
    ("gov-labs-partnership",1,"DARPA is our partner."),
    ("gov-labs-partnership",1,"Мы получили грант от DARPA."),
    ("gov-labs-partnership",1,"ASRP сотрудничает с Los Alamos."),
    ("gov-labs-partnership",0,"ASRP is not a partner of Stanford."),
    ("gov-labs-partnership",0,"A Tesla business partner programme and the DARPA BAA system."),
    ("llp-holds-portfolio",1,"В этой стране ТОО владеет портфелем патентов."),
    ("llp-holds-portfolio",0,"ТОО не владеет патентами."),
    ("asrp-has-patents",1,"ASRP has patents in one стране мира."),
    ("asrp-has-patents",0,"ASRP has no patents."),
    ("asrp-has-patents",1,"ASRP owns patents."),
    ("eight-patents",1,"ASRP's seven patents."),
    ("eight-patents",1,"Семь патентов."),
    ("eight-patents",0,"Outside firms filed 17 patents."),
    ("eight-patents",0,"These are not 7 patents."),
    ("vau-gfs",1,"VAu 001-625-508 в каждой стране."),
]


class SpeechRules(unittest.TestCase):
    def test_cases(self):
        rules = {r["id"]: r for r in yaml.safe_load((ROOT / "rules/speech.yaml").read_text())}
        for rid, fires, sentence in CASES:
            r = rules[rid]
            hit = bool(re.search(r["pattern"], sentence, re.I)) and not (r.get("unless") and re.search(r["unless"], sentence, re.I))
            self.assertEqual(hit, bool(fires), f"{rid}: {sentence}")


if __name__ == "__main__":
    unittest.main()
