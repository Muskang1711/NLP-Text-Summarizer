📘 Text Summarizer

A Text Summarization Tool built as part of the Artificial Intelligence course at BITS Pilani.
This project demonstrates multiple approaches to automatically generate summaries of text, ranging from statistical methods to information extraction and query-based summarization.

🚀 Features

Extractive summarization based on TF-IDF weighting

Query-based summarization for user-specific summaries

Information extraction using syntactic and semantic analysis

Preprocessing steps like stopword removal, normalization, synonym replacement

Supports sentence ranking and summary generation

🧠 Algorithms Implemented
1. Automatic Extraction Based on Weighting

This approach treats sentences and words as ordered sequences and follows these steps:

Weighting of words using TF-IDF

Term Frequency (TF): Number of times a word appears in a document

Inverse Document Frequency (IDF): 
1
/
Number of documents the word appears in
1/Number of documents the word appears in

Weighting of sentences by summing word weights

Filtering sentences above a threshold

Ordering selected sentences as in the original text

✅ Relies on statistical properties of terms.
✅ Includes parameters like word location, syntactic structure, title presence, etc.

2. Automatic Summary Extraction Based on User Query

This approach is query-driven and computes sentence weights using:

Sentence weight via TF-IDF

Query relevance weight (number of sentences where the query occurs)

🔎 Use case: Query-based summarization (e.g., searching "student wizard magic potions" may retrieve Harry Potter summaries).

3. Information Extraction Approach

This method improves upon statistical extraction by performing semantic and grammatical analysis:

Preprocess text (remove punctuation, expand short forms, etc.)

Annotate words with POS (Part-of-Speech) tags

Extract subject-verb-object triplets

Filter invalid triplets (past participles, infinitives, conditional clauses, etc.)

Generate noun phrases, verb phrases, prepositional phrases

Rank generated sentences using document frequency

Merge sentences and perform reduction for readability

✅ Produces more coherent and meaningful summaries than statistical extraction
✅ Useful for intelligent agents requiring semantic understanding

⚙️ Installation & Usage
# Clone the repository
git clone https://github.com/yourusername/text-summarizer.git
cd text-summarizer

# Install dependencies
pip install -r requirements.txt

# Run summarizer (example)
python summarizer.py --text "your input text here" --method tfidf

📌 Applications

Document summarization

Query-based search engines

AI agents with semantic knowledge

Content recommendation

📄 License

This project is developed as part of coursework at BITS Pilani.
Feel free to use for educational and research purposes.