# When the Law Changes Mid-Course: a Regulatory-Change Case Study

**How three legal changes were traced through an 18-week Commercial Law course: 26 files reviewed, 391 paragraphs rewritten, every earlier version kept, and a small tool that measures the change.**

*Caso de estudio sobre gestión de cambio normativo. Resumen en español al final.*

## The problem

Teaching materials, client guides and templates go stale silently. A slide that cites a repealed law looks exactly as authoritative as one that cites the law in force. In 2026, while teaching Commercial Law II at a Salvadoran university, I had to bring a full course (slides, reading guides, supplementary readings, exams and answer keys) in line with three changes.

## The three waves

| Wave | What changed | Files reviewed | Paragraphs changed |
| --- | --- | --- | --- |
| 1. New Intellectual Property Law | Legislative Decree 66/2024, in force since 17 February 2025, unified copyright, distinctive signs and patents in one law, repealed the 2002 trademarks law and the 1993 IP law, and turned the IP Registry into the Salvadoran Intellectual Property Institute (ISPI) | 8 | 87 |
| 2. Sole-proprietor limited liability company (EIRL) regime in force | The materials described incorporation by public deed; the regime in force works through the Commercial Registry form, a prior inventory certified by an external auditor and free capital | 17 | 161 |
| 3. Precise legal basis | Generic references ("the bankruptcy regime of the Commercial Code") replaced by exact articles, and a procedural correction: the bankruptcy rules of the repealed procedural laws were extended by Legislative Decree 377/2010 until a new law exists | 3 | 143 |
| **Total** | | **28 comparisons (26 files)** | **391** |

Two files were reviewed and needed no change; reviewing them still counts, because "checked and unchanged" is an answer.

## Method

1. **Back up before touching anything.** Each wave has its own snapshot folder (`_Respaldo_pre-LPI`, `_Respaldo_pre-EIRL-vigente`, `_Respaldo_pre-base-legal`), so any version can be restored or compared.
2. **Map the blast radius.** A legal change reaches slides, reading guides, readings, the syllabus, exams and answer keys. Exams and keys were reviewed in the same pass (4 assessment files), so students were never graded on the old rule.
3. **Make the change visible to readers.** The IP update added an explicit "regulatory alert" slide: which law changed, what it repealed, the transitional regime and the one change most likely to catch a practitioner (trade names now registered for 10 renewable years instead of indefinitely).
4. **Cite articles, not bodies of law.** "Commercial Code" became "arts. 498–502 and 619-I C.Com."; a citation that cannot be checked cannot be trusted.
5. **Measure the change** with [`medir_cambios.py`](medir_cambios.py), which compares two folders of .pptx/.docx files paragraph by paragraph without external dependencies.

## Before and after (examples)

| Before | After |
| --- | --- |
| Distinctive signs: emblem and trademark — Trademarks Law | Distinctive signs: emblem and trademark — Intellectual Property Law (Book III) |
| From legal design to the public deed | From legal design to the Commercial Registry form |
| Specific assets assigned to the company, described and valued in the deed | Free capital (art. 606) and a prior inventory certified by an external auditor (arts. 602–605) |
| Legal basis: bankruptcy regime of the C.Com. and CPCM | Legal basis: arts. 2, 498–502 and 619-I C.Com.; arts. 78–79 LPM; D.L. 377/2010 |

## The same discipline in practice

The method carried over to client documents: client guides were updated to cite the Ley Crecer Juntos instead of the repealed LEPINA, and the firm's templates carry a rule that the repealed law is never cited as current.

## Why it matters for legal engineering

Regulatory-change monitoring is a core function in legal ops and compliance. This case shows the full loop on a real corpus: detect the change, map every affected document, update with exact citations, keep versions, and measure the result.

## Try the tool

```bash
python medir_cambios.py <old_folder> <new_folder>            # Markdown table + total
python medir_cambios.py <old_folder> <new_folder> --detalle  # also prints changed lines
```

The course files are not published; the tool works on any pair of folders.

## Disclaimer

Legal statements describe the updates as made in the course materials in 2026. Check the law in force before relying on them.

## Resumen en español

Caso de estudio de la actualización de un curso completo de Derecho Mercantil II ante tres cambios: la nueva Ley de Propiedad Intelectual (D.L. 66/2024), el régimen vigente de la EIRL y la precisión de la base legal concursal. Se revisaron 26 archivos y cambiaron 391 párrafos, con respaldo de cada versión anterior. Incluye `medir_cambios.py`, que mide los cambios entre dos versiones de un conjunto de presentaciones y documentos Word.

---
Roberto Calderón · Abogado de la República de El Salvador
