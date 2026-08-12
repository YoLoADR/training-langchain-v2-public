"""Checkpoint 1 — Après l'étape 1 (LLMs vs Chat Models et hallucinations).

3 questions à choix multiples. Seuil de réussite: 2/3.
Lancez: python ateliers/atelier-01-llm-prompts-parsers/checkpoints/check_1.py
"""

import sys

QUESTIONS = [
    {
        "question": "Quelle est la différence entre un LLM (completion API) et un Chat Model (messages API) ?",
        "choices": [
            "a) Aucune différence, ce sont la même chose",
            "b) Le LLM prend du texte en entrée/sortie, le Chat Model prend des messages avec des rôles (system, human, ai)",
            "c) Le LLM est plus rapide, le Chat Model plus précis",
            "d) Le LLM utilise OpenAI, le Chat Model utilise Anthropic",
        ],
        "answer": "b",
        "explanation": "Le LLM (completion API) envoie/reçoit du texte brut. "
        "Le Chat Model utilise des messages structurés avec des rôles (system, human, ai).",
    },
    {
        "question": "Qu'est-ce qu'une hallucination LLM ?",
        "choices": [
            "a) Un bug du modèle qui plante",
            "b) Une réponse plausible mais fausse, inventée faute de données réelles",
            "c) Une réponse trop lente",
            "d) Une réponse en mauvais français",
        ],
        "answer": "b",
        "explanation": "Une hallucination est une réponse statistiquement plausible mais factuellement "
        "fausse. Le modèle prédit des tokens probables sans vérification factuelle.",
    },
    {
        "question": "Que se passe-t-il si on pose une question sur un CV que le LLM n'a jamais vu ?",
        "choices": [
            "a) Le LLM dit 'Je ne sais pas'",
            "b) Le LLM refuse de répondre",
            "c) Le LLM invente une réponse plausible (hallucination)",
            "d) Le LLM plante",
        ],
        "answer": "c",
        "explanation": "Sans accès aux données, le LLM prédit des tokens statistiquement plausibles. "
        "Il répond avec confiance, mais tout est inventé.",
    },
]


def run_checkpoint():
    print("=" * 60)
    print("  Checkpoint 1 — LLMs vs Chat Models et hallucinations")
    print("=" * 60)
    print()

    score = 0
    for i, q in enumerate(QUESTIONS, 1):
        print(f"Question {i}/{len(QUESTIONS)}: {q['question']}")
        for choice in q["choices"]:
            print(f"  {choice}")
        answer = input("\n  Votre réponse (a/b/c/d): ").strip().lower()

        if answer == q["answer"]:
            print(f"  ✓ Correct ! {q['explanation']}")
            score += 1
        else:
            print(f"  ✗ Incorrect. La bonne réponse était '{q['answer']}'.")
            print(f"    {q['explanation']}")
        print()

    print("=" * 60)
    print(f"  Score: {score}/{len(QUESTIONS)}")

    if score >= 2:
        print("  ✓ Checkpoint réussi ! Vous pouvez passer à l'étape 2 (Output Parsers).")
    else:
        print("  ✗ Checkpoint échoué. Revoyez la section LLMs vs Chat Models du carnet de bord.")
    print("=" * 60)

    return 0 if score >= 2 else 1


if __name__ == "__main__":
    sys.exit(run_checkpoint())
