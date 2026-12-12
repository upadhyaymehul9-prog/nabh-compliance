# -*- coding: utf-8 -*-
"""MOM.9 policy and SOP (implantable prostheses and devices). Content rules: no source, no line."""
H = "«Hospital Name»"

P9 = dict(n=9, title="Policy on Implantable Prostheses and Medical Devices",
  purpose=[
    "To make sure that implantable prostheses and devices in " + H + " are bought and used under written "
    "guidance, that the patient and family are told about the implant and the precautions, and that the batch and "
    "serial number of every implant are recorded so that it can be traced.",
    "It applies to the surgeons and doctors who implant devices, the nurses, the store and purchase staff, the "
    "medicine committee and the management.",
    "Where a line follows a rule of law, the rule is named in the text. Lines taken from the Ministry's Hospital "
    "Manual or from another named source say so. All other lines are good practice and are marked so."],
  topics=[
    ("Written guidance on buying and using implants", [
      "The medicine committee approves each implantable prosthesis or device before it is bought (see policy MOM.1). The "
      "approval is written in a register (good practice).",
      "The Medical Devices Rules, 2017 (rule 88) allow a person who holds a valid licence to sell, or a "
      "registration certificate in Form MD-42, to supply invasive medical devices to be implanted through "
      "surgery to a hospital for its patient against a delivery challan. The seller must make sure the specified "
      "storage conditions are met. A cash or credit memo is made for devices that are supplied and used in the "
      "surgery, and the seller keeps the record.",
      "The hospital buys implants only from a seller who holds such a licence or certificate (good practice). It "
      "checks the licence or certificate before the first purchase and writes it in the register.",
      "When an implant arrives, the store checks the name, the size, the batch and serial number, the expiry date "
      "where one is given, the pack and the storage condition against the order, and writes them in the "
      "goods-receipt register (good practice).",
      "The Hospital Manual sets steps for the prevention of infection in implant surgery (section 3.29). The "
      "hospital follows them.",
      "The hospital writes down who may implant each kind of device (good practice). The names are on the page "
      "\"Fill once before use\".",
      "Rule 89 of the Medical Devices Rules, 2017 deals with the recall of a medical device. If a recall "
      "notice reaches the hospital, the batch and serial numbers in the logbook are used to find the patients "
      "(good practice)."]),
    ("Telling the patient and family", [
      "Before the implant, the surgeon or a trained person tells the patient and the family about the implant, "
      "why it is needed, what to expect, and the precautions to take afterwards (good practice).",
      "What was said is written in the record and the patient or the family signs (good practice).",
      "The patient is told to keep the implant details given at discharge and to show them to any doctor who treats "
      "the patient later (good practice)."]),
    ("Recording the batch and serial number", [
      "The batch number and serial number of each implant are written in three places: the patient's medical "
      "record, the hospital's master logbook of implants, and the discharge summary.",
      "The Medical Devices Rules, 2017 ask the manufacturer of an implantable device to require its agents or "
      "distributors to keep records of distribution (quality management schedule, item 7.5.3.2.2). A hospital "
      "record of the implant lets the hospital take part in this tracing.",
      "A sticker from the pack, if one is supplied, is put in the record (good practice).",
      "The master logbook has one line for each implant: the date, the patient's ID, the device, the "
      "size, the batch and serial number, the manufacturer, the seller, the surgeon and the place where the "
      "implant was recorded (good practice).",
      "Every month, a person other than the one who keeps the logbook checks it against the patients' records "
      "and the goods-receipt register (good practice)."]),
    ("Checking and putting right", [
      "The hospital checks from time to time that implants were approved, that patients were told, and that the "
      "batch and serial numbers are in all three places (good practice).",
      "The quality officer reports deviations to the Quality and Safety Committee (Hospital Manual, section "
      "18.08).",
      "Each action has a name, a date and a status and is followed until it is closed (good practice)."]),
  ],
  req=[("MOM.9.a", "Commitment*", "Written guidance on buying and using implantable prostheses and devices", "2.1"),
       ("MOM.9.b", "Commitment", "Patient and family are counselled, including precautions", "2.2"),
       ("MOM.9.c", "Commitment", "Batch and serial number are written in the patient's record, the implant "
                                  "logbook and the discharge summary", "2.3")],
  refs=["NABH", "MDR88", "DGHSM9"])


S9 = dict(file="SOP_MOM.9.a_to_c_implantable_prostheses_devices.docx", no="«MOM/SOP/09»",
  short="SOP: Implantable Prostheses and Devices",
  title="Implantable Prostheses and Devices", codes="MOM.9.a to MOM.9.c",
  purpose="This procedure explains how an implant is bought and received, how the patient and family are told, and "
          "how the batch and serial number are recorded and checked.",
  sections=[
    ("Who does what", [("table", [
      ["Role", "What this person does under this SOP"],
      ["Surgeon", "Tells the patient and family, uses the implant, and writes its details in the record."],
      ["Store or purchase person", "Buys from a licensed seller, checks the implant on arrival and writes the "
                                   "goods-receipt register."],
      ["Nurse", "Checks the implant before use, puts the pack sticker in the record and writes the logbook."],
      ["Person who checks the logbook (named by the hospital)", "Checks the logbook each month and signs."],
      ["Committee", "Approves the implants and reads the monthly check."]],
      [45, 120])]),
    ("Buying and receiving an implant", [("steps", [
      "Buy only an implant that the medicine committee has approved (SOP MOM.1).",
      "Buy only from a seller who holds a valid licence to sell, or a registration certificate in Form MD-42. "
      "Check the licence or certificate before the first purchase (Medical Devices Rules, 2017, rule 88).",
      "If the implant comes against a delivery challan, check the challan against the order and check that the "
      "storage conditions were kept. Ask the seller for the cash or credit memo for implants used (rule 88).",
      "On arrival, check the name, size, batch and serial number, expiry date where one is given, the pack and "
      "the storage condition against the order.",
      "Write them in Record 01. If a check fails, do not accept the implant."]),
      "Note: the hospital decides who may implant each kind of device and writes it on the page \"Fill once before "
      "use\". Follow the infection prevention steps for implant surgery in section 3.29 of the Hospital Manual."]),
    ("Telling the patient and family", [("steps", [
      "Before the surgery, the surgeon or a trained person tells the patient and the family about the implant, why "
      "it is needed, what to expect, and the precautions to take afterwards.",
      "Write what was said in the record. The patient or the family signs in Record 02.",
      "At discharge, give the patient the implant details and tell the patient to show them to any doctor who "
      "treats the patient later."])]),
    ("Recording the batch and serial number", [("steps", [
      "Before use, the nurse reads the batch and serial number from the pack and checks them against the "
      "order.",
      "Write the batch and serial number in the patient's record, in the master logbook and in the discharge "
      "summary. Use Record 03 as the logbook.",
      "Put the pack sticker in the record, if one is supplied.",
      "Every month, a person other than the keeper of the logbook checks it against the patients' records and "
      "Record 01. Write the result in Record 04 and sign.",
      "If a difference is found, look into it and tell the medicine committee.",
      "If a recall notice for a device reaches the hospital, use the logbook to find the patients who have the "
      "batch, and tell the surgeon (Medical Devices Rules, 2017, rule 89)."])]),
    ("Checking and putting problems right", [("steps", [
      "Check from time to time that implants were approved, patients were told, and the batch and serial number "
      "are in all three places.",
      "The quality officer reports deviations to the Quality and Safety Committee (Hospital Manual, section 18.08).",
      "Write each action with a name, a date and a status. Follow it until it is closed."])]),
  ],
  refs=["MDR88", "DGHSM9"],
  map=[["Who does what", "NABH (2022)"],
       ["Buying and receiving an implant", "The Medical Devices Rules, 2017; Directorate General of Health Services "
                                           "(2025)"],
       ["Telling the patient and family", "The hospital's own rule (good practice)"],
       ["Recording the batch and serial number", "The Medical Devices Rules, 2017; the hospital's own rule (good "
                                                  "practice)"],
       ["Checking and putting problems right", "Directorate General of Health Services (2025)"]],
  fill=["Hospital name",
        "Who may implant each kind of device",
        "Who buys implants, and the sellers the hospital uses with their licence or certificate numbers",
        "Who checks the logbook each month",
        "How the patient and family are told, and in what language"])
