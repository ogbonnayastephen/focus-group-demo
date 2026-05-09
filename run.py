import anthropic
import os
from dotenv import load_dotenv

load_dotenv()
client = anthropic.Anthropic()

def load_file(path):
    with open(path, 'r') as f:
        return f.read()

def load_personas():
    personas = []
    for filename in sorted(os.listdir('personas')):
        if filename.endswith('.md'):
            content = load_file(f'personas/{filename}')
            personas.append(content)
    return personas

def evaluate(copy, personas, threshold=4.5):
    persona_block = "\n\n".join(personas)
    prompt = "You are a synthetic focus group facilitator.\n\nHere are your personas:\n" + persona_block + "\n\nEvaluate this marketing copy from each persona's perspective.\nFor each persona provide:\n- Score: X/5\n- Gut reaction (1 sentence in their voice)\n- Main objection\n- What would raise their score\n\nCopy to evaluate:\n" + copy + "\n\nEnd with AVERAGE SCORE: X.X\nIf every persona scored " + str(threshold) + " or above, also write APPROVED on the final line."

    message = client.messages.create(
        model="claude-opus-4-5",
        max_tokens=1500,
        messages=[{"role": "user", "content": prompt}]
    )
    return message.content[0].text

def rewrite(original, current, feedback):
    prompt = "You are an expert marketing copywriter.\n\nOriginal copy:\n" + original + "\n\nCurrent version:\n" + current + "\n\nFocus group feedback:\n" + feedback + "\n\nRewrite the copy to address every objection and raise all scores to 4.5+.\nKeep the core message intact.\nReturn only the improved copy, nothing else."

    message = client.messages.create(
        model="claude-opus-4-5",
        max_tokens=1500,
        messages=[{"role": "user", "content": prompt}]
    )
    return message.content[0].text

def main():
    newsletter = load_file('newsletter.md')
    personas = load_personas()
    threshold = 4.5
    max_iterations = 4
    current = newsletter

    print("=" * 60)
    print("SYNTHETIC FOCUS GROUP — SESSION STARTING")
    print("=" * 60)
    print("Personas loaded: " + str(len(personas)))
    print("Pass threshold: " + str(threshold) + "/5")
    print("Max iterations: " + str(max_iterations))

    for i in range(1, max_iterations + 1):
        print("\n" + "=" * 60)
        print("ITERATION " + str(i))
        print("=" * 60)
        print("\nCOPY UNDER REVIEW:\n")
        print(current)
        print("\nEVALUATING...\n")

        feedback = evaluate(current, personas, threshold)
        print(feedback)

        if "APPROVED" in feedback:
            print("\nALL PERSONAS CLEARED.")
            print("\nFINAL APPROVED COPY:")
            print("\n" + "=" * 60)
            print(current)
            print("=" * 60)
            break

        if i < max_iterations:
            print("\nREWRITING FOR ITERATION " + str(i + 1) + "...\n")
            current = rewrite(newsletter, current, feedback).strip()
        else:
            print("\nMAX ITERATIONS REACHED.")
            print("\nBEST VERSION ACHIEVED:")
            print("\n" + "=" * 60)
            print(current)
            print("=" * 60)

if __name__ == "__main__":
    main()