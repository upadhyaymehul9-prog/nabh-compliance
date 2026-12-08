# -*- coding: utf-8 -*-
"""References used by the SHCO AAC set. APA style. (text, link)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "shco_aac2"))
import build_sample as B  # noqa: E402

REF = {
    "NABH": B.REF_NABH, "CEA": B.REF_CEA, "H1": B.REF_CEA_H1, "H2": B.REF_CEA_H2, "EHR": B.REF_EHR,
    "SBAR": B.REF_SBAR, "NHSSBAR": B.REF_SBARNHS, "INC": B.REF_INC, "KUL": B.REF_KUL, "MCCD": B.REF_MCCD, "WHOID": B.REF_WHO,
    "IITT": B.REF_WHO_TR, "SK": B.REF_SK,
    "GCLP": ("Indian Council of Medical Research. (2021). Guidelines for good clinical laboratory practices "
             "(GCLP) (2nd ed.). ",
             "https://icmr.gov.in/icmrobject/custom_data/pdf/resource-guidelines/GCLP_Guidelines_2020_Final.pdf"),
    "AERB16": ("Atomic Energy Regulatory Board. (2016). Radiation safety in manufacture, supply and use of "
               "medical diagnostic X-ray equipment (Safety Code No. AERB/RF-MED/SC-3, Rev. 2). ",
               "https://mgw3.aerb.gov.in/images/PDF/RF-MED-SC-3.pdf"),
    "AERB25": ("Atomic Energy Regulatory Board. (2025). Radiation sources, equipment and installations "
               "(Safety Code No. AERB/RF/SC). ", "https://aerb.gov.in/storage/uploads/documents/regdocVN4jt.pdf"),
    "PNDT": ("The Pre-conception and Pre-natal Diagnostic Techniques (Prohibition of Sex Selection) Act, "
             "No. 57 of 1994, §§ 18, 29 (India). ",
             "https://www.py.gov.in/sites/default/files/pre-conception-pre-natal-diagnostic-techniquest-act1994.pdf"),
    "PNDTR": ("The Pre-conception and Pre-natal Diagnostic Techniques (Prohibition of Sex Selection) Rules, "
              "1996, rr. 9, 17 (India). ", "https://tncea.dmrhs.tn.gov.in/pdf/PC_PNDT_Rules_1996_Notification.pdf"),
    "NEWS2": ("Royal College of Physicians. (2017). National Early Warning Score (NEWS) 2: Standardising the "
              "assessment of acute-illness severity in the NHS. ",
              "https://www.rcp.ac.uk/media/a4ibkkbf/news2-final-report_0_0.pdf"),
    "LQSI": ("World Health Organization. (n.d.). Make a procedure for selection and regular monitoring of the "
             "functioning of referral laboratories. Laboratory Quality Stepwise Implementation tool. ",
             "https://extranet.who.int/lqsi/content/make-procedure-selection-and-regular-monitoring-functioning-referral-laboratories"),
    "ACRCOM": ("American College of Radiology. (2025). ACR practice parameter for communication of diagnostic "
               "imaging findings. ", "https://gravitas.acr.org/PPTS/GetDocumentView?docId=74"),
    "ACRCM": ("American College of Radiology. (n.d.). ACR manual on contrast media. ",
              "https://www.acr.org/Clinical-Resources/Clinical-Tools-and-Reference/Contrast-Manual"),
    "ACRMR": ("American College of Radiology. (2024). ACR manual on MR safety. ",
              "https://www.acr.org/Quality-Safety/Radiology-Safety/MR-Safety"),
}
REF["AIIMS"] = ("All India Institute of Medical Sciences, New Delhi. (2017). Needle stick injury. ",
                "https://aiims.edu/index.php/en/notices/265-biomedical/7355-needle-stick-injury")
CEA_KEYS = {"CEA", "H1", "H2"}

REF["BMW"] = ("Ministry of Environment, Forest and Climate Change. (2016). Bio-medical waste management rules, "
              "2016. Government of India. (Copy published in a compendium by the Delhi Government) ",
              "https://dpcc.delhi.gov.in/sites/default/files/DPCC/generic_multiple_files/"
              "finalised-bmw-bookpagenumberpdf-386700f3867e507cfae009196f9a8629.pdf")
REF["NCDC"] = ("National Centre for Disease Control. (2020). National guidelines for infection prevention and control "
               "in healthcare facilities. Ministry of Health and Family Welfare. ",
               "https://ncdc.mohfw.gov.in/uploads/pdf/amr19.pdf")
REF["WHOHO"] = ("World Health Organization Collaborating Centre for Patient Safety Solutions. (2007, May). "
                "Communication during patient hand-overs (Patient Safety Solutions, Vol. 1, Solution 3). "
                "World Health Organization. ",
                "https://cdn.who.int/media/docs/default-source/patient-safety/patient-safety-solutions/"
                "ps-solution3-communication-during-patient-handovers.pdf")
