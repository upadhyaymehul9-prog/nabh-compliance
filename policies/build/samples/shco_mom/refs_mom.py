# -*- coding: utf-8 -*-
"""Extra references for the SHCO MOM set. Added to the shared REF table."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "shco_aac"))
from refs import REF  # noqa: E402

REF["DRULES"] = ("The Drugs Rules, 1945, rr. 65(2), 65(4), 65(7), 65(9)(b) and Schedule K item 5A (India). Central "
                 "Drugs Standard Control Organization copy: rule 65(2) is on page 41, 65(4) on page 44, 65(7) and 65(9)(b) on "
                 "page 46, and Schedule K item 5A on pages 522 to 523 of the file. ",
                 "https://cdsco.gov.in/opencms/resources/UploadCDSCOWeb/2022/drug_rules/Drugs%20Rules,%201945.pdf")
REF["PCIREG"] = ("Pharmacy Council of India. (2015). Pharmacy Practice Regulations, 2015, reg. 9.1(f)(vii), p. 33 "
                 "(Gazette of India No. 17, 16 January 2015). ",
                 "https://pci.nic.in/pdf/Pharmacy%20Practice%20Regulations.pdf")
REF["WHODTC"] = ("Holloway, K., & Green, T. (Eds.). (2003). Drug and therapeutics committees: A practical guide "
                 "(WHO/EDM/PAR/2004.1). World Health Organization. ", "https://iris.who.int/handle/10665/68553")
REF["NLEM"] = ("Ministry of Health and Family Welfare. (2022). National list of essential medicines 2022. "
               "Government of India. ", "https://qps.nhsrcindia.org/sites/default/files/2022-09/nlem2022.pdf")
REF["JFMPC"] = ("Saravdekar, S., Shukla, V. K., Upadhya, O. P., Rai, M., & Giri, K. (2019). Implementation of "
                "principles of pharmacoeconomics and pharmacovigilance to achieve optimal financial and therapeutic "
                "benefits through WHO - Essential medicine policy and adoption of NLEM-based hospital formulary "
                "policy. Journal of Family Medicine and Primary Care, 8(6), 1987–1993. ",
                "https://doi.org/10.4103/jfmpc.jfmpc_287_19")
REF["MDRFAQ"] = ("Central Drugs Standard Control Organization. (n.d.). Frequently asked questions on Medical "
                 "Devices Rules, 2017 (FAQ 1, p. 2). Ministry of Health and Family Welfare. ",
                 "https://www.cdsco.gov.in/opencms/export/sites/CDSCO_WEB/Pdf-documents/MDfAq24.pdf")
REF["MDR"] = ("The Medical Devices Rules, 2017, G.S.R. 78(E), 31 January 2017 (India). Central Drugs Standard "
              "Control Organization. ", "https://cdsco.gov.in/opencms/opencms/en/Acts-and-rules/Medical-Devices-Rules/")

# MOM only: add page numbers (rule book 5.12). The shared AAC/COP text is not changed.
REF["INC"] = ("World Health Organization. (2020). Patient safety incident reporting and learning systems: "
              "Technical report and guidance (pp. 2, 4, 35 and 36). ",
              "https://www.who.int/publications/i/item/9789240010338")

# ---- MOM.2 references ----
_DRURL = "https://cdsco.gov.in/opencms/resources/UploadCDSCOWeb/2022/drug_rules/Drugs%20Rules,%201945.pdf"
REF["DRSTORE"] = ("The Drugs Rules, 1945, rule 64(1) and Schedule N items 2 and 3 (India). Central Drugs Standard "
                  "Control Organization copy: rule 64(1) is on page 39 and Schedule N on pages 674 to 676 of the file. ",
                  _DRURL)
REF["PCIREG2"] = ("Pharmacy Council of India. (2015). Pharmacy Practice Regulations, 2015, reg. 2(b) (pp. 27 to 28) "
                  "and reg. 9.1(g)(ii) (pp. 33 to 34) (Gazette of India No. 17, 16 January 2015). ",
                  "https://pci.nic.in/pdf/Pharmacy%20Practice%20Regulations.pdf")
REF["DGHSM"] = ("Directorate General of Health Services. (2025). Hospital manual, sections 2.44 to 2.50 (pp. 12 to "
                "13), 3.47 (pp. 19 to 20) and 4.08(i) (p. 33). Ministry of Health and Family Welfare, Government of "
                "India. ",
                "https://vmmc-sjh.mohfw.gov.in/sites/default/files/Hospital%20Manual%2C%20April%202025%2C%20DGHS%2C%20MoHFW%20-%2001.04.2025.pdf")
REF["WHOHR"] = ("World Health Organization. (2019). Medication safety in high-risk situations (WHO/UHC/SDS/2019.10), "
                "pp. 11 and 13. ", "https://www.who.int/publications/i/item/WHO-UHC-SDS-2019.10")
REF["WHOLASA"] = ("WHO Collaborating Centre for Patient Safety Solutions. (2007). Look-alike, sound-alike medication "
                  "names (Patient Safety Solutions, Vol. 1, Solution 1), suggested actions 1.a to 1.e. World Health "
                  "Organization. ",
                  "https://cdn.who.int/media/docs/default-source/patient-safety/patient-safety-solutions/ps-solution1-look-alike-sound-alike-medication-names.pdf")

# ---- MOM.3 references ----
REF["DRPRESC"] = ("The Drugs Rules, 1945, rule 65(9) to (11A) (India). Central Drugs Standard Control Organization "
                  "copy, pages 46 to 47 of the file. ", _DRURL)
REF["NMC2002"] = ("Medical Council of India. (2002). Indian Medical Council (Professional Conduct, Etiquette and "
                  "Ethics) Regulations, 2002, amended up to 8 October 2016, regulations 1.4.1 and 1.5. National "
                  "Medical Commission. ",
                  "https://nmc.org.in/page/rules-regulations-rules-regulations-of-erstwhile-mci-code-of-medical-ethics-regulations-2002")
REF["PCIREG3"] = ("Pharmacy Council of India. (2015). Pharmacy Practice Regulations, 2015, reg. 9.1(a), (b), (e) "
                  "and (f) (p. 33) (Gazette of India No. 17, 16 January 2015). ",
                  "https://pci.nic.in/pdf/Pharmacy%20Practice%20Regulations.pdf")
REF["DGHSM3"] = ("Directorate General of Health Services. (2025). Hospital manual, sections 1.66 (p. 6), 1.72 (p. 7), "
                 "2.17 (p. 11), 2.51 to 2.53 (p. 13), 3.06 and 3.09 (p. 16), 3.16 to 3.18 (p. 17), 3.45 (p. 19), "
                 "3.52 (p. 21), 12.05 to 12.07 (p. 72), 12.26 to 12.31 (pp. 73 to 74), 18.08 (p. 94) and "
                 "Appendix I item 30 (p. 106). Ministry of Health and Family Welfare, Government of India. ",
                 "https://vmmc-sjh.mohfw.gov.in/sites/default/files/Hospital%20Manual%2C%20April%202025%2C%20DGHS%2C%20MoHFW%20-%2001.04.2025.pdf")
REF["WHOH5"] = ("World Health Organization. (2014). The High 5s Project: Standard operating protocol. Assuring "
                "medication accuracy at transitions in care: Medication reconciliation (Version 3), pp. 8, 10 "
                "and 13. ",
                "https://cdn.who.int/media/docs/default-source/patient-safety/high5s/h5s-sop.pdf")
REF["WHOPOLY"] = ("World Health Organization. (2019). Medication safety in polypharmacy: Technical report "
                  "(WHO/UHC/SDS/2019.11). ",
                  "https://www.who.int/publications/i/item/medication-safety-in-polypharmacy-technical-report")
REF["NCCVERB"] = ("National Coordinating Council for Medication Error Reporting and Prevention. (2015). "
                  "Recommendations to reduce medication errors associated with verbal medication orders and "
                  "prescriptions. ",
                  "https://www.nccmerp.org/recommendations-reduce-medication-errors-associated-verbal-medication-orders-and-prescriptions")
REF["NCCWRITE"] = ("National Coordinating Council for Medication Error Reporting and Prevention. (2015). "
                   "Recommendations to enhance accuracy of prescription/medication order writing. ",
                   "https://www.nccmerp.org/recommendations-enhance-accuracy-prescription-writing")

# ---- MOM.4 to MOM.9 references ----
_HMURL = "https://vmmc-sjh.mohfw.gov.in/sites/default/files/Hospital%20Manual%2C%20April%202025%2C%20DGHS%2C%20MoHFW%20-%2001.04.2025.pdf"
_WHOPS = "https://cdn.who.int/media/docs/default-source/patient-safety/patient-safety-solutions/"
REF["DGHSM4"] = ("Directorate General of Health Services. (2025). Hospital manual, sections 2.51 to 2.53 (p. 13), "
                 "3.09 and 3.10 (p. 16), 3.18 (p. 17), 12.05 to 12.07 (p. 72), 12.26 to 12.31 (pp. 73 to 74) and "
                 "18.08 (p. 94). Ministry of Health and Family Welfare, Government of India. ", _HMURL)
REF["DGHSM5"] = ("Directorate General of Health Services. (2025). Hospital manual, sections 2.44 and 2.46 to 2.50 "
                 "(pp. 12 to 13), 3.47 (pp. 19 to 20), 4.08(i) (p. 33) and 18.08 (p. 94). Ministry of Health and "
                 "Family Welfare, Government of India. ", _HMURL)
REF["DGHSM6"] = ("Directorate General of Health Services. (2025). Hospital manual, sections 3.04 and 3.09 to 3.10 "
                 "(p. 16), 3.25 (p. 17) and 18.08 (p. 94). Ministry of Health and Family Welfare, Government of "
                 "India. ", _HMURL)
REF["DGHSM7"] = ("Directorate General of Health Services. (2025). Hospital manual, sections 3.09 to 3.10 (p. 16), "
                 "3.45 (p. 19) and 18.08 (p. 94). Ministry of Health and Family Welfare, Government of India. ", _HMURL)
REF["DGHSM8"] = ("Directorate General of Health Services. (2025). Hospital manual, sections 3.25 (p. 17), 3.47 "
                 "(pp. 19 to 20), 4.08(ii) (p. 33), 4.13(ix) (p. 34) and 9.45 (p. 64). Ministry of Health and "
                 "Family Welfare, Government of India. ", _HMURL)
REF["DGHSM9"] = ("Directorate General of Health Services. (2025). Hospital manual, sections 3.29 (pp. 17 to 18), "
                 "11.23 (p. 70) and 18.08 (p. 94). Ministry of Health and Family Welfare, Government of India. ", _HMURL)
REF["NMC113"] = ("Medical Council of India. (2002). Indian Medical Council (Professional Conduct, Etiquette and "
                 "Ethics) Regulations, 2002, amended up to 8 October 2016, regulations 1.1.3, 1.4.1 and 1.5. National "
                 "Medical Commission. ",
                 "https://nmc.org.in/page/rules-regulations-rules-regulations-of-erstwhile-mci-code-of-medical-ethics-regulations-2002")
REF["PCIREG4"] = ("Pharmacy Council of India. (2015). Pharmacy Practice Regulations, 2015, reg. 9.1(a), (b), (f), (g) "
                  "and (h) (pp. 33 to 34) (Gazette of India No. 17, 16 January 2015). ",
                  "https://pci.nic.in/pdf/Pharmacy%20Practice%20Regulations.pdf")
REF["DRSUB"] = ("The Drugs Rules, 1945, rule 65(10), (11) and (11A) (India). Central Drugs Standard Control "
                "Organization copy, pages 46 to 47 of the file. ", _DRURL)
REF["DRX"] = ("The Drugs Rules, 1945, rule 65(12) (India). Central Drugs Standard Control Organization copy, page 47 "
              "of the file. ", _DRURL)
REF["CDSCOREC"] = ("Central Drugs Standard Control Organization. (2024). Guidelines on recall and rapid alert system "
                   "for drugs (effective 18 July 2024), pp. 4, 8 and 12 of the file. Ministry of Health and Family "
                   "Welfare. ",
                   "https://cdsco.gov.in/opencms/export/sites/CDSCO_WEB/Pdf-documents/biologicals/Guidelinerapid24.pdf")
REF["WHOS2"] = ("WHO Collaborating Centre for Patient Safety Solutions. (2007). Patient identification (Patient "
                "Safety Solutions, Vol. 1, Solution 2), suggested actions. World Health Organization. ",
                _WHOPS + "ps-solution2-patient-identification.pdf")
REF["WHOS5"] = ("WHO Collaborating Centre for Patient Safety Solutions. (2007). Control of concentrated electrolyte "
                "solutions (Patient Safety Solutions, Vol. 1, Solution 5). World Health Organization. ",
                _WHOPS + "ps-solution5-control-concentrated-electrolyte-solutions.pdf")
REF["WHOS7"] = ("WHO Collaborating Centre for Patient Safety Solutions. (2007). Avoiding catheter and tubing "
                "mis-connections (Patient Safety Solutions, Vol. 1, Solution 7), suggested actions. World Health "
                "Organization. ",
                _WHOPS + "ps-solution7-avoiding-catheter-and-tubing-miss-connections.pdf")
REF["NCCDEF"] = ("National Coordinating Council for Medication Error Reporting and Prevention. (n.d.). About "
                 "medication errors: What is a medication error. ", "https://www.nccmerp.org/about-medication-errors")
REF["PVPI"] = ("Indian Pharmacopoeia Commission. (n.d.). Suspected adverse drug reaction reporting form (version "
               "1.4). Ministry of Health and Family Welfare. ",
               "https://www.ipc.gov.in/images/ADR_Reporting_Form_1.4_Version.pdf")
REF["NDPS"] = ("The Narcotic Drugs and Psychotropic Substances Act, 1985, section 8 (India). India Code. ",
               "https://www.indiacode.nic.in/bitstream/123456789/18974/1/narcotic-drugs-and-psychotropic-substances-act-1985.pdf")
REF["AERBNM"] = ("Atomic Energy Regulatory Board. (n.d.). Nuclear medicine: Regulatory requirements for a nuclear "
                 "medicine facility. Government of India. ",
                 "https://www.aerb.gov.in/english/regulatory-facilities/radiation-facilities/application-in-medicine/nuclear-medicine1")
REF["AERBSC2"] = ("Atomic Energy Regulatory Board. (2011). Nuclear medicine facilities (AERB safety code AERB/RF-MED/"
                  "SC-2 (Rev. 2)), sections 3.3.2 and 3.4.2 (file pages 17 to 18). Government of India. ",
                  "https://www.aerb.gov.in/images/PDF/CodesGuides/RadiationFacility/MedicalApplicationsInvolvingRadiation/3.pdf")
REF["NIOSH"] = ("National Institute for Occupational Safety and Health. (2023). Managing hazardous drug exposures: "
                "Information for healthcare settings (DHHS (NIOSH) Publication No. 2023-130), file pages 8, 33 and "
                "54. Centers for Disease Control and Prevention. ",
                "https://www.cdc.gov/niosh/docs/2023-130/2023-130.pdf")
REF["MDR88"] = ("The Medical Devices Rules, 2017, rule 88 (file page 74) and rule 89, and the traceability "
                "requirement for implantable devices in item 7.5.3.2.2 of the quality management schedule (file "
                "page 151) (India). Central Drugs Standard Control Organization copy, 248 pages. ",
                "https://cdsco.gov.in/opencms/resources/UploadCDSCOWeb/2022/m_device/mdr,%202017%20(1).pdf")
