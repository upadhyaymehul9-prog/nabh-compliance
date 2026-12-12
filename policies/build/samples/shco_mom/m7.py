# -*- coding: utf-8 -*-
"""MOM.7 policy and SOP (monitoring). Content rules: SHCO_WRITING_RULES.md (no source, no line)."""
H = "«Hospital Name»"

P7 = dict(n=7, title="Policy on Monitoring After Medications Are Given",
  purpose=[
    "To make sure that patients in " + H + " are watched after a medicine is given, that medicines are changed "
    "when the watching shows a need, that near misses, medication errors and bad drug reactions are written down "
    "and reported, and that the hospital learns from them.",
    "It applies to the doctors and nurses who care for patients, the pharmacist, the medicine committee and the "
    "management.",
    "Where a line follows a rule of law, the rule is named in the text. Lines taken from the Ministry's Hospital "
    "Manual or from another named source say so. All other lines are good practice and are marked so."],
  topics=[
    ("Watching the patient after a dose", [
      "The doctor writes in the record what is to be watched after a medicine is given and for how long, where "
      "this matters for the medicine (good practice).",
      "The nurse watches the patient as the doctor has written, and writes what is seen. The Hospital Manual asks "
      "that entries in the case sheet are signed, named, dated and timed.",
      "A patient or family member who sees a problem is asked to tell the nurse (good practice).",
      "Any bad reaction to a medicine is written down and reported, as the Hospital Manual asks (section 3.45)."]),
    ("Changing a medicine when monitoring shows a need", [
      "The doctor reads the record of what was seen and decides whether to continue, change or stop the medicine "
      "(good practice).",
      "The decision, the reason, the date, the time and the doctor's signature are written in the case sheet. "
      "This follows the Hospital Manual on case-sheet entries.",
      "The nurse and the pharmacist are told of the change (good practice)."]),
    ("Writing down near misses, medication errors and bad drug reactions", [
      "NCC MERP counts as a medication error any avoidable event that can lead to wrong use of a medicine or to "
      "harm to a patient.",
      "A near miss is an event that could have caused harm but did not. In this policy, a near miss, a medication "
      "error and a bad drug reaction are all written down (good practice).",
      "The WHO technical report on incident reporting and learning systems describes how such systems are "
      "set up and used. The hospital uses one form for all three (good practice).",
      "Anyone who works in the hospital may report. The hospital does not blame the reporter for reporting (good "
      "practice).",
      "The Indian Pharmacopoeia Commission publishes a suspected adverse drug reaction reporting form. The "
      "hospital decides who sends a report on a bad drug reaction to the Commission, and writes it on the page "
      "\"Fill once before use\"."]),
    ("Reporting and analysing within a set time", [
      "The hospital sets the time within which a report is made and the time within which it is analysed. No "
      "Indian rule that sets these times was found for the sources used here. The times are on the page "
      "\"Fill once before use\".",
      "The Hospital Manual asks the quality officer to report deviations to the Quality and Safety Committee "
      "(section 18.08).",
      "The analysis asks what happened, why it happened and how it can be prevented (good practice). The WHO "
      "technical report describes the analysis and learning from incidents.",
      "If a patient was harmed, the treating doctor and the management are told at once (good practice)."]),
    ("Action from the analysis", [
      "The medicine committee reads the analysis and decides the action to correct the problem and to prevent it coming "
      "back (good practice).",
      "Each action has a name, a date and a status and is followed until it is closed (good practice).",
      "The medicine committee looks at all reports from time to time to see patterns, such as the same medicine or "
      "the same ward coming up again (good practice).",
      "What the hospital learned is shared with the staff (good practice)."]),
  ],
  req=[("MOM.7.a", "Commitment*", "Patients are monitored after a medication is given", "2.1"),
       ("MOM.7.b", "Commitment", "Medications are changed on the basis of monitoring", "2.2"),
       ("MOM.7.c", "CORE*", "Near misses, medication errors and bad drug reactions are captured", "2.3"),
       ("MOM.7.d", "Commitment*", "They are reported and analysed within a set time", "2.4"),
       ("MOM.7.e", "Commitment", "Action is taken from the analysis", "2.5")],
  refs=["NABH", "NCCDEF", "DGHSM7", "INC", "PVPI"])


S7 = dict(file="SOP_MOM.7.a_to_e_post_administration_monitoring.docx", no="«MOM/SOP/07»",
  short="SOP: Monitoring After Medications Are Given",
  title="Monitoring After Medications Are Given", codes="MOM.7.a to MOM.7.e",
  purpose="This procedure explains how patients are watched after a medicine is given, how a medicine is changed, "
          "how a near miss, medication error or bad drug reaction is reported and analysed, and how action is "
          "taken.",
  sections=[
    ("Who does what", [("table", [
      ["Role", "What this person does under this SOP"],
      ["Treating doctor", "Writes what to watch, reads the record, changes the medicine, and is told of any "
                          "event."],
      ["Nurse", "Watches the patient, writes what is seen, and reports an event."],
      ["Pharmacist", "Is told of any change and helps with analysis of medicine events."],
      ["Person who analyses events (named by the hospital)", "Analyses each report within the time the hospital "
                                                              "fixes."],
      ["Committee", "Reads the analysis, decides the action and looks at patterns."]],
      [45, 120])]),
    ("Watching the patient", [("steps", [
      "The doctor writes what is to be watched after the medicine and for how long.",
      "The nurse watches the patient as written. Write what you see, the date, the time and your name "
      "(Hospital Manual, section 3.10). Use Record 01.",
      "Ask the patient or the family to call you if they notice anything new.",
      "If you see a bad reaction, call the doctor at once and write it down (Hospital Manual, section 3.45)."])]),
    ("Changing a medicine", [("steps", [
      "The doctor reads what was written and decides whether to continue, change or stop the medicine.",
      "Write the decision, the reason, the date, the time and your signature in the case sheet. Write it also in "
      "Record 02.",
      "Tell the nurse and the pharmacist of the change."])]),
    ("Reporting a near miss, an error or a bad drug reaction", [("steps", [
      "A near miss, a medication error or a bad drug reaction is written down by the person who finds it. Use the "
      "hospital's one form. Write it in Record 03.",
      "Write: the date and time; the patient's ID; the medicine; what happened or nearly happened; what was "
      "done; and the name of the person reporting.",
      "Tell the treating doctor at once if a patient may be harmed.",
      "No one is blamed for reporting.",
      "For a bad drug reaction, the person named by the hospital decides whether to send a report to the Indian "
      "Pharmacopoeia Commission on its suspected adverse drug reaction reporting form."]),
      "Note: the hospital writes who sends reports to the Indian Pharmacopoeia Commission on the page \"Fill "
      "once before use\"."]),
    ("Analysing the report", [("steps", [
      "Send the report to the person named by the hospital within the time set on the page \"Fill once before "
      "use\".",
      "The person analyses: what happened, why it happened and how it can be prevented.",
      "Write the date reported, the date analysed and the finding in Record 04.",
      "Send the analysis to the medicine committee. The quality officer reports deviations to the Quality and Safety "
      "Committee (Hospital Manual, section 18.08)."])]),
    ("Taking action", [("steps", [
      "The medicine committee reads the analysis and decides the action to correct the problem and prevent it coming back.",
      "Write each action with a name, a date and a status in Record 05. Follow it until it is closed.",
      "At the interval the hospital fixes, look at all reports to see patterns, for example the same medicine or "
      "the same ward.",
      "Share what was learned with the staff."])]),
  ],
  refs=["NCCDEF", "DGHSM7", "INC", "PVPI"],
  map=[["Who does what", "NABH (2022)"],
       ["Watching the patient", "Directorate General of Health Services (2025)"],
       ["Changing a medicine", "The hospital's own rule (good practice); Directorate General of Health Services "
                               "(2025)"],
       ["Reporting a near miss, an error or a bad drug reaction", "NCC MERP; WHO (2020); Indian Pharmacopoeia "
                                                                  "Commission"],
       ["Analysing the report", "WHO (2020); Directorate General of Health Services (2025)"],
       ["Taking action", "The hospital's own rule (good practice)"]],
  fill=["Hospital name",
        "The time within which a report is made, and the time within which it is analysed",
        "Who analyses the reports",
        "Who sends reports on bad drug reactions to the Indian Pharmacopoeia Commission",
        "How often the medicine committee looks at all reports for patterns"])
