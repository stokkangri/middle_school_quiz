# Botany practice (Science Olympiad 2027, Division B)

Practice set for middle school Botany. Open `index.html` from a local web server or from GitHub Pages. The quiz reads `questions.json`.

At the start, choose difficulty, topic or all topics, how many questions, and whether correct answers show after each question or only at the end. Questions are drawn at random. Skip leaves a question blank so it can be answered later. Reveal shows the answer and that question scores 0. The results page shows points, topic and difficulty performance, and every answer.

## Where more questions come from

Write original questions from sources you may study and paraphrase. Do not paste official Science Olympiad tests, invitational exams, or the starter pack's exam wording into the bank. Those are copyrighted.

Use these as the study base:

- The 2027 Division B Botany rules on [soinc.org](https://www.soinc.org/botany-b). The rules list the topics. They are not a question bank.
- [OpenStax Biology 2e](https://openstax.org/books/biology-2e/pages/26-introduction), plant unit, chapters 26–32. It is Creative Commons licensed. Paraphrase it, and keep the credit if you copy a figure.
- The starter-pack diagrams already cropped into `images/pack/`. New image questions should use those crops, not a color key that names the answer.
- A field guide, a dichotomous key, and live specimens for station-style identification.

The file `tools/expansion.json` is a large set of original practice questions built from that topic list. Regenerate it with `python3 tools/build_expansion.py`, then merge it with `python3 tools/add_questions.py tools/expansion.json`.

## Add a question

1. Ask an LLM to turn your question into one JSON object using the prompt below.
2. Paste the object into the **questions** array in `questions.json`, with a comma between objects. Keep the `id` unique.
3. Refresh the quiz. Or paste the JSON into **Add questions for this practice**, then use **Download this bank** and replace `questions.json` if you want to keep it.

### Prompt

```
Write ONE original middle school Science Olympiad Botany B practice question as a single JSON object and nothing else.
Season 2027 Division B. Do not copy official test wording.
Use a new id. difficulty is "easy", "medium", or "hard".
topic must be one of: plant_cells, roots, stems, leaves, spores, flowers_seeds, growth, transport, plant_groups, history, genetics, photosynthesis, taxonomy, evolution, cycles, plant_uses, competition, gmos, food_products, diseases.
type must be one of: multiple_choice, multi_select, true_false, free_response, label, data_analysis.
Include a short explanation a 6th–8th grader can learn from.
multiple_choice: options array and answer string that exactly matches one option.
multi_select: options array and answer array of the correct option strings.
true_false: answer is true or false, not a string.
free_response: answer string plus accept array of allowed phrases.
label: diagram is flower, seed, root_tip, or leaf, or include an svg string. labels is [{ "key": "A", "answer": "petal", "accept": ["petal"] }]. Optional wordBank.
data_analysis: include chart, table, or image, plus options and answer for a choice question, or answer and accept for a typed question.
An image question can add "image": "images/pack/example.png" and "imageAlt". Use "credit" when the figure needs a source line.
chart types: bar with points [{label, value}], line with series [{name, points:[{label, value}]}], grouped_bar with groups and series [{name, values}].
```

Graph numbers in this bank are practice patterns for coaching, not measurements from a published study, except the chlorophyll absorption figure, which is credited on the question.

## Figures from the starter pack

Division B diagrams live in `images/pack/`. Questions that use them are in the bank with ids starting `pack-`. The crops leave off color-key legends that would name the answer.

```
python3 tools/extract_starter_pack.py
python3 tools/crop_figures.py
python3 tools/add_questions.py tools/pack_questions.json
```

`tools/crops.json` lists each crop as fractions of the page: left, top, right, bottom. Study slides need `--rotation 90` (the default). The exam pages later in the PDF are already upright, so use `--rotation 0` for those. Rendered pages and OCR text stay in `tools/work/` and are not part of the quiz.
