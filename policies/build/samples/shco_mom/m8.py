# -*- coding: utf-8 -*-
"""MOM.8 policy and SOP (narcotics, psychotropics, chemotherapy, radioactive agents). No source, no line."""
H = "«Hospital Name»"

P8 = dict(n=8, title="Policy on Narcotic Drugs, Psychotropic Substances, Chemotherapy and Radioactive Agents",
  purpose=[
    "To make sure that narcotic drugs, psychotropic substances, chemotherapy agents and radioactive agents are handled "
    "safely in " + H + ": prescribed by the right people, stored securely, prepared and given by qualified "
    "people, and fully recorded.",
    "It applies to the doctors who prescribe, the pharmacist, the nurses, the people who prepare and give "
    "chemotherapy or radioactive agents, the medicine committee and the management.",
    "If the hospital does not use chemotherapy agents or radioactive agents, it writes \"not used here\" on the "
    "page \"Fill once before use\" and the parts of this policy on them do not apply. The hospital decides this.",
    "Where a line follows a rule of law, the rule is named in the text. Lines taken from the Ministry's Hospital "
    "Manual or from another named source say so. All other lines are good practice and are marked so."],
  topics=[
    ("Using these medicines safely", [
      "The Narcotic Drugs and Psychotropic Substances Act, 1985 (section 8) says that no person may produce, "
      "manufacture, possess, sell, purchase, transport, warehouse, use or consume a narcotic drug or psychotropic "
      "substance except for medical or scientific purposes, and in the manner and to the extent the Act, the "
      "Rules or orders made under it allow.",
      "The Rules made under the Act, and the rules of each State, differ. The hospital finds out the rules that "
      "apply to it and writes the licence or permission it holds on the page \"Fill once before use\". Ask a "
      "lawyer or the State Drugs Controller for the rules that apply to your hospital.",
      "The Hospital Manual asks that high-risk and narcotic drugs are given under medical supervision.",
      "The hospital keeps a list of the narcotic drugs and psychotropic substances it uses (good practice)."]),
    ("Who may prescribe", [
      "Only a doctor with a recognised qualification and a valid registration may practise modern medicine "
      "(Indian Medical Council regulations, 2002, regulation 1.1.3).",
      "The hospital keeps a written list of the doctors who may prescribe these medicines (good practice). The "
      "list is checked against the Act, the Rules and the State rules that apply.",
      "The pharmacist and the nurse check the order against the list before the medicine is issued or given "
      "(good practice)."]),
    ("Storing securely", [
      "The Drugs Rules, 1945 (rule 65(12)) say that Schedule X substances are stored under lock and key in a "
      "cupboard or drawer kept only for them, or in a separate part of the premises that only responsible persons "
      "can enter.",
      "The Hospital Manual asks for storage under double lock and key and for records of use, administration and "
      "disposal.",
      "The Hospital Manual asks that a narcotic register is kept in the theatre, the labour room and the "
      "recovery room.",
      "The hospital names the people who hold the keys (good practice). The names are on the page \"Fill once "
      "before use\".",
      "At each change of shift, the stock is counted against the register by two people, and both sign "
      "(good practice)."]),
    ("Chemotherapy agents", [
      "NIOSH says that a written risk management plan is needed for hazardous drugs, and that it should be part of "
      "the safety management system (NIOSH, 2023).",
      "NIOSH says that workers should be trained, and should show that they are competent, before they work with "
      "hazardous drugs. It also says that access to the areas where they are used should be limited.",
      "NIOSH sets out the controls and protective equipment for each activity, for example receiving, unpacking "
      "and storing hazardous drugs (Chapter 8). The hospital follows these (NIOSH, 2023).",
      "Only people qualified and trained to do so prepare and give chemotherapy agents. The hospital writes who "
      "they are on the page \"Fill once before use\" (good practice).",
      "The Hospital Manual does not cover chemotherapy agents."]),
    ("Radioactive agents", [
      "A hospital that wishes to run a nuclear medicine facility goes through the AERB safety code on nuclear "
      "medicine facilities and the Atomic Energy (Radiation Protection) Rules, 2004, and obtains regulatory consent "
      "from the Atomic Energy Regulatory Board through its web-based system eLORA (AERB).",
      "The AERB safety code says that the nuclear medicine physician has the responsibility of dose "
      "administration and of keeping records: the patient's name, the procedure, the radiopharmaceutical and "
      "quantity prescribed, the name and signature of the physician and the date, and the name and signature of the "
      "person who gives the radiopharmaceutical and the date.",
      "The code says that the physician prevents any misadministration and reports one promptly to the licensee and "
      "the competent authority. It also says that the physician obtains informed consent from the patient's "
      "relatives before a therapeutic dose.",
      "The code says that the nuclear medicine technologist ensures the quality of the radiopharmaceutical, the "
      "route and the accuracy of the dose before it is given.",
      "The code sets the qualifications of the physician and the technologist. Only people with those "
      "qualifications prepare and give radioactive agents.",
      "The Hospital Manual does not cover radioactive agents."]),
    ("Keeping records", [
      "The Hospital Manual asks for records of use, administration and disposal of narcotic drugs.",
      "For each narcotic drug and psychotropic substance, the register shows: stock received, each issue, each "
      "dose given to a patient, any waste or disposal, and the stock left (good practice).",
      "A person other than the one who keeps the register checks it every month against the stock and signs "
      "(good practice). A difference is looked into and reported to the medicine committee (good practice).",
      "For chemotherapy agents, the record shows the patient, the agent, the dose, who prepared it and who gave it "
      "(good practice).",
      "For radioactive agents, the records the AERB safety code asks for are kept (see above)."]),
  ],
  req=[("MOM.8.a", "Commitment*", "These medications are used safely", "2.1"),
       ("MOM.8.b", "Commitment", "They are prescribed by appropriate caregivers", "2.2"),
       ("MOM.8.c", "Commitment", "They are stored securely", "2.3"),
       ("MOM.8.d", "Commitment", "Chemotherapy and radioactive agents are prepared safely and given by qualified "
                                  "people", "2.4 and 2.5"),
       ("MOM.8.e", "Commitment", "Use, administration and disposal are recorded", "2.6")],
  refs=["NABH", "NDPS", "NMC113", "DRX", "DGHSM8", "NIOSH", "AERBNM", "AERBSC2"])


S8 = dict(file="SOP_MOM.8.a_to_e_narcotics_chemo_radioactive.docx", no="«MOM/SOP/08»",
  short="SOP: Narcotics, Psychotropics, Chemotherapy and Radioactive Agents",
  title="Narcotics, Psychotropics, Chemotherapy and Radioactive Agents", codes="MOM.8.a to MOM.8.e",
  purpose="This procedure explains how narcotic drugs and psychotropic substances are prescribed, stored, issued "
          "and recorded, how chemotherapy and radioactive agents are prepared and given, and how the registers are "
          "checked.",
  sections=[
    ("Who does what", [("table", [
      ["Role", "What this person does under this SOP"],
      ["Prescriber (doctor on the list)", "Writes the order."],
      ["Pharmacist", "Checks the order against the list, issues the medicine and keeps the register."],
      ["Nurse", "Receives the medicine, gives it under medical supervision and records it."],
      ["Key holder (named by the hospital)", "Holds the keys to the store."],
      ["Person who prepares and gives chemotherapy or radioactive agents", "Is qualified and trained, follows the "
                                                                          "written plan and records the work."],
      ["Person who checks the register (named by the hospital)", "Checks the register each month and signs."],
      ["Committee", "Reads the monthly summary and any difference."]],
      [45, 120])]),
    ("Prescribing", [("steps", [
      "Only a doctor on the hospital's list prescribes these medicines. The list is Record 02.",
      "The pharmacist and the nurse check that the prescriber is on the list before the medicine is issued or "
      "given.",
      "If the prescriber is not on the list, do not issue or give the medicine. Tell the prescriber and the "
      "medicine committee."]),
      "Note: the hospital writes the licence or permission it holds under the Act and the State rules on the "
      "page \"Fill once before use\"."]),
    ("Storing and issuing", [("steps", [
      "Keep these medicines under double lock and key (Hospital Manual, section 3.47). Keep Schedule X substances in "
      "a cupboard or drawer kept only for them, or in a separate part of the premises that only responsible "
      "persons can enter (Drugs Rules, 1945, rule 65(12)).",
      "Only the key holders named by the hospital hold the keys.",
      "Issue only against a written order from a prescriber on the list.",
      "Write each issue in the register at once.",
      "Keep a narcotic register in the theatre, the labour room and the recovery room (Hospital Manual, section "
      "4.13).",
      "At each change of shift, two people count the stock against the register. Both sign in Record 03. This "
      "is good practice."])]),
    ("Giving the medicine", [("steps", [
      "Give narcotic drugs and other high-risk medicines under medical supervision (Hospital Manual, section "
      "3.25). Follow SOP MOM.6.",
      "Write the dose given in the register and in the case sheet.",
      "If part of a dose is wasted, write what was wasted. A second person sees the waste and signs.",
      "Return any unused medicine to the pharmacist and write it in the register."])]),
    ("Chemotherapy agents", [("steps", [
      "Use only if the hospital gives chemotherapy. Otherwise write \"not used here\" on the page \"Fill once "
      "before use\".",
      "Follow the hospital's written risk management plan (NIOSH, 2023).",
      "Only a person who has been trained, and has shown competence, prepares or gives the agent (NIOSH, "
      "2023).",
      "Limit access to the area where the agents are used (NIOSH, 2023).",
      "Use the controls and protective equipment that NIOSH sets out for each activity, for example receiving, "
      "unpacking and storing (NIOSH, 2023, Chapter 8).",
      "Write the patient, the agent, the dose, who prepared it and who gave it in Record 04."])]),
    ("Radioactive agents", [("steps", [
      "Use only if the hospital has the consent of the Atomic Energy Regulatory Board. Otherwise write \"not used "
      "here\" on the page \"Fill once before use\".",
      "Only the nuclear medicine physician and the technologist with the qualifications in the AERB safety code "
      "prepare and give these agents.",
      "The technologist checks the quality of the radiopharmaceutical, the route and the accuracy of the dose "
      "before it is given (AERB safety code, section 3.4.2).",
      "Write: the patient's name, the procedure, the radiopharmaceutical and quantity prescribed, the physician's "
      "name and signature and the date, and the name and signature of the person who gave it and the date "
      "(AERB safety code, section 3.3.2). Use Record 04.",
      "Obtain informed consent from the patient's relatives before a therapeutic dose (AERB safety code, section "
      "3.3.2).",
      "If a misadministration happens, report it at once to the licensee and the competent authority (AERB "
      "safety code, section 3.3.2)."])]),
    ("Checking the register", [("steps", [
      "Every month, a person other than the one who keeps the register checks it against the stock. Write the "
      "result in Record 05 and sign.",
      "If there is a difference, do not close the register. Look into it. Write it in Record 06.",
      "Tell the medicine committee of any difference and of what was found.",
      "Keep the register and the records for the time the hospital or the law requires."]),
      "Note: the hospital writes the period of keeping on the page \"Fill once before use\". Ask a lawyer or "
      "the State Drugs Controller for the period that applies."]),
    ("Training", [("steps", [
      "The hospital teaches everyone who handles these medicines the written steps in this SOP, and for chemotherapy "
      "agents the plan, before they work alone (NIOSH, 2023).",
      "Write each teaching session in Record 01."])]),
  ],
  refs=["NDPS", "NMC113", "DRX", "DGHSM8", "NIOSH", "AERBNM", "AERBSC2"],
  map=[["Who does what", "NABH (2022)"],
       ["Prescribing", "The Narcotic Drugs and Psychotropic Substances Act, 1985; Medical Council of India (2002)"],
       ["Storing and issuing", "The Drugs Rules, 1945; Directorate General of Health Services (2025)"],
       ["Giving the medicine", "Directorate General of Health Services (2025)"],
       ["Chemotherapy agents", "NIOSH (2023)"],
       ["Radioactive agents", "Atomic Energy Regulatory Board (2011); Atomic Energy Regulatory Board (n.d.)"],
       ["Checking the register", "Directorate General of Health Services (2025); the hospital's own rule (good "
                                 "practice)"],
       ["Training", "NIOSH (2023)"]],
  fill=["Hospital name",
        "The licence or permission the hospital holds under the Narcotic Drugs and Psychotropic Substances Act and "
        "the State rules",
        "The list of narcotic drugs and psychotropic substances the hospital uses",
        "The key holders for the store",
        "Whether chemotherapy is used here, and who may prepare and give it",
        "Whether radioactive agents are used here, and the AERB consent held",
        "Who checks the register each month, and the period for which records are kept"])
