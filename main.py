def summarize_text(text, num_sentences=2):
    sentences = text.split(".")

    clean_sentences = []

    for sentence in sentences:
        sentence = sentence.strip()
        if sentence:
            clean_sentences.append(sentence)

    if num_sentences > len(clean_sentences):
       print(f"Requested {num_sentences} sentences, but only {len(clean_sentences)} available. Returning all sentences.")
       num_sentences = len(clean_sentences)

    summary = ". ".join(clean_sentences[:num_sentences])
    return summary + "."

while True:
    text = input("\nEnter paragraph (or type 'exit'): ")

    if text.lower() == "exit":
        break

    num = int(input("How many sentences in summary? "))

    # header = "\n" + "="*40 + "\n" + "        🧠 AI TEXT SUMMARIZER " + "\n" + "="*40 + "\n"
    header = f"""
    {"="*40}
            🧠 AI TEXT SUMMARIZER
    {"="*40}
    """
    result = header +"\n\n📥 Original Text: \n" + text + "\n\n📌 Summary: \n" + summarize_text(text, num)
    summary = summarize_text(text, num)
    print(result)

    with open("summary.txt", "w", encoding="utf-8") as file:
        file.write(result)