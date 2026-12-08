# Rule book: writing SHCO Policy, SOP and Record

Agreed by Mk on 8 December 2026. For the **SHCO module only**. Never change an HCO file under these rules.

**Model to copy:** the AAC.2 sample set in `policies/build/samples/shco_aac2/` (built by `build_sample.py`).

## 1. Before writing

1. Discuss the plan with Mk and get a clear yes.
2. Read the standard in the NABH SHCO 3rd Edition book. List every objective element. An asterisk means written guidance is needed.
3. Find the sources first. Write after that.

## 2. The most important rule: no source, no line

1. Write only what we can support with a real reference.
2. Never invent a time limit, number, designation or step.
3. If there is no good source, tell Mk. Decide together. Do not fill the gap quietly.
4. Open and read the source. If only a summary or a copy could be read, say so to Mk.

## 3. Which source to use first

1. Indian law and Indian court judgments.
2. Indian government guidance (Health Ministry, Registrar General and others).
3. Indian professional bodies and Indian journals.
4. WHO or other international sources, where there is no good Indian one.

For every source, check:
- Is it still in force?
- Is it for all hospitals, or only some (government, armed forces, one State)?
- Is it **law** or only **good practice**? Tell Mk which.
- Some States have their own law. Gujarat has its own Clinical Establishments Act, 2021.

## 4. How to write

1. Simple, easy English. Full sentences. Do not shorten so much that the meaning is lost.
2. **Never copy the NABH book word for word.** Say it in our own words.
3. Explain every system, method or tool the document names (for example triage or SBAR): what it is, how to use it, and its source. (Exception: rule 8 below.)
4. A **policy** says what the hospital does. An **SOP** says how, step by step.
5. The SOP must be detailed enough for a new staff member to follow.
6. Policy, SOP and record must not disagree with each other.
7. Never write "follow our written method" unless that method is written in the document.
8. **Author permission.** If a tool, score, method or process needs its author's or owner's permission, write only its name and tell the user to take the author's permission before using it. Do not write its items, points, cut-offs or steps, in the policy, SOP or record. The hospital's own care steps (for example how to prevent a fall) stay. Tell the user whom to ask, with a link to the owner or the original article in the references: we only connect the user with the author. Check the permission terms before printing any score. If the terms are not clear, treat it as needing permission and tell Mk.

## 5. References

1. APA style.
2. All references at the **end**. No citation after sentences.
3. Alphabetical order. Ignore a leading "The".
4. If no year is printed, write (n.d.). Do not guess a year.
5. The SOP also has a table: "Which reference supports which section".
6. Every reference listed must be used, and every part must have a reference.
7. Every reference must have a **clickable link**.
8. Click every link before showing Mk. It must open, and it must open the **correct document**, not a home page, a search page or a different document.
9. Use the official website first (government, court, journal DOI, WHO). Use a copy only if there is no official page, and tell Mk.
10. If a source has no working link, tell Mk and decide together.
11. One agreed exception: the NABH standards book is listed without a link, because no free official copy has been found.
12. For a law or a long document, write the **page number** of each section we use. Link to the document or its official information page. Do not use `#page=N` links or India Code `/server/api/` file links: Word could not open them.
13. A link that works in a browser may still fail in Word. Ask Mk to click new links in the Word file before publishing.

## 6. No scattered blanks

1. No "Our hospital's method" lines in the policy.
2. No small blank tables inside the SOP.
3. One page at the end of the SOP: **"Fill once before use"**. Only items we cannot know, such as names and phone numbers.
4. The control table at the top (version, dates, prepared, reviewed, approved) stays blank for the hospital.

## 7. Layout

Follow the HCO chapter 1 format, as shown in the sample.

**Policy:** title, hospital name, standard code, control table, 1 Purpose and scope, 2 Policy (headed topics), 3 NABH requirements covered (table in our own words), 4 References, Disclaimer.

**SOP:** title, control table, Purpose, step-by-step sections, tables for tools, Training, Annexures, References, Disclaimer, "Fill once" page.

**Record:** what the record shows, a log sheet with only the columns that are needed, one example row marked for training only, "Checked by", References.

**Disclaimer, in all documents:** it is a template; it is not legal advice; it is not issued or approved by NABH or any government body; rights in the NABH standards remain with NABH. Name only laws that the document really uses.

No drafting notes inside any file.

## 8. Checks before showing Mk

1. Build the files and look at every page.
2. Compare the text with the NABH book for copied sentences.
3. Check chapter name, chapter number (AAC is chapter 1), objective element codes and record numbers.
4. Check policy, SOP and record against each other.
5. Test every reference link (see section 5).
6. Check every score or scale table (each row, point and cut-off) against its original. If the original cannot be opened, check it against a second, independent copy. Never trust one copy: a printed table can miss rows. Tell Mk which tables were checked only against copies.

## 9. Saving and publishing

1. Work on a test branch. Send Mk the files.
2. Publish only after Mk says yes.
3. Saving to git does **not** change the live site. The files must also be uploaded to Supabase Storage (see `CLAUDE.md`).
4. Never ask for or print the secret key.

## 10. What to tell Mk after each standard

In easy English: what was done, which sources are only good practice, what a doctor or lawyer should check, and what is still missing.

## Still open on the AAC.2 sample

1. Medico-legal cases: Mk decided (8 Dec 2026) not to write detailed steps. Write only that rules may differ by State and must be checked.
2. Done (8 Dec 2026): same name method written. Brought dead follows State rules.
3. Triage: whether to use the AIIMS Triage Protocol for age 14 and above, with the WHO chart for children.
4. Whether to add India's National Patient Safety Implementation Framework as a reference.
