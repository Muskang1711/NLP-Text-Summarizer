import spacy

# Load English NLP model
nlp = spacy.load("en_core_web_sm")

def extract_svo(text):
    """
    Extract Subject-Verb-Object tuples from text using spaCy dependency parsing
    """
    doc = nlp(text)
    svos = []

    for sent in doc.sents:
        subject = None
        verb = None
        obj = None

        for token in sent:
            # Identify subject
            if "subj" in token.dep_:
                subject = token.text

            # Identify verb
            if token.pos_ == "VERB":
                verb = token.text

            # Identify object
            if "obj" in token.dep_:
                obj = token.text

        if subject and verb and obj:
            svos.append([subject, verb, obj])

    return svos


def generate_summary(svos, max_sentences=5):
    """
    Generate a naive summary by reconstructing SVO sentences
    """
    summary_sentences = []
    for svo in svos[:max_sentences]:
        sentence = " ".join(svo)
        summary_sentences.append(sentence)
    return " ".join(summary_sentences)


# Read input files
with open("gift-of-magi.txt") as f1, open("the-skylight-room.txt") as f2, open("the-cactus.txt") as f3:
    text1 = f1.read()
    text2 = f2.read()
    text3 = f3.read()

# Extract SVOs
tuples1 = extract_svo(text1)
tuples2 = extract_svo(text2)
tuples3 = extract_svo(text3)

# Generate summaries
summary1 = generate_summary(tuples1)
summary2 = generate_summary(tuples2)
summary3 = generate_summary(tuples3)

# Print results
print("gift-of-magi:\n", summary1)
print("\n\nthe-skylight-room:\n", summary2)
print("\n\nthe-cactus:\n", summary3)
