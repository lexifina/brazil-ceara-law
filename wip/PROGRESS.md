# brazil-ceara-law (gitlaw-scraper-dell, 2026-10-30)

Private. Source: ALECE ementário of Leis Complementares (www2.al.ce.gov.br/legislativo/ementario/lc.htm, lc<N>.htm pages,
Word HTML, robots 404). www.al.ce.gov.br robots: `*` Disallow /banco-de-imagens/download/ only. Gate: pass (footer
"Todos os direitos reservados" recorded in LICENSE with Lei 9.610 art. 8 IV).
- Done: 345 LCs (20-lc-01..07, oldest first by enactment), all PUBLISHed; main 7d45078 then the LC 13 "(VETADO)" fix.
  Left out: 8 pages 404, 12 without a heading, 7 altered with undated notes, 1 duplicate, 1 empty.
- Rules: earlier wordings = struck (<s>); notes = parentheses "(Nova redação dada pela ...)", "(Acrescido pela ...)",
  "(Revogado pela ...)", "(Vide ...)" etc. ("(VETADO)" is text, kept); "VOLTAR" and "O texto desta Lei não substitui..."
  left out. Unaltered = as enacted, dated by the D.O. in the heading; altered = text in force, dated by the latest note
  date (two-digit years: >40 = 19xx). Word <![if ...]> markers are markup (check_letters strips them).
- Constituição: only a 28 MB typeset PDF book on www.al.ce.gov.br (storage/anexos/Cj9a...pdf, cached): needs a PDF parser
  with page furniture and inline-note removal. Ordinary Leis: www2.al.ce.gov.br/legislativo/lei_ordinaria.htm.
- fetch.py PID 42928 finished (3 s apart).
