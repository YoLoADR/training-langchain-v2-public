"""Checkpoint final — Validation AT01 (LLM + Prompts + Output Parsers).

5 questions à choix multiples. Oriente vers Sprint/Bonus/continuation.
Lancez: python ateliers/atelier-01-llm-prompts-parsers/checkpoints/check_final.py
"""

import sys

QUESTIONS = [
    {
        "question": "Que fait temperature=0 vs temperature=0.9 ?",
        "choices": [
            "a) 0 = toujours la même réponse, 0.9 = réponses variées",
            "b) 0 = réponses rapides, 0.9 = réponses lentes",
            "c) 0 = anglais, 0.9 = français",
            "d) Aucune différence",
        ],
        "answer": "a",
        "explanation": "À temperature=0, le modèle choisit toujours le token le plus probable (déterministe). "
        "À temperature=0.9, il puise dans des tokens moins probables (créatif, non-déterministe).",
    },
    {
        "question": "Que fait un PydanticOutputParser ?",
        "choices": [
            "a) Il colorise la sortie du LLM",
            "b) Il valide la sortie du LLM et la convertit en objet Pydantic typé",
            "c) Il limite la taille de la sortie",
            "d) Il traduit la sortie en français",
        ],
        "answer": "b",
        "explanation": "Le PydanticOutputParser définit un schéma Pydantic, valide la sortie du LLM "
        "et retourne un objet Python typé (ex: CVInfo avec nom, compétences, expériences).",
    },
    {
        "question": "Pourquoi le system prompt est-il important ?",
        "choices": [
            "a) Il accélère le modèle",
            "b) Il définit le rôle et le comportement du modèle (ex: 'Tu es un recruteur')",
            "c) Il est obligatoire pour utiliser l'API",
            "d) Il réduit le coût des tokens",
        ],
        "answer": "b",
        "explanation": "Le system prompt définit le rôle, le ton et les contraintes du modèle. "
        "Sans lui, le modèle répond hors sujet ou de manière générique.",
    },
    {
        "question": "Que se passe-t-il si max_tokens=50 ?",
        "choices": [
            "a) Le modèle refuse de répondre",
            "b) La réponse est tronquée au milieu d'une phrase",
            "c) Le modèle répond plus vite",
            "d) Le modèle utilise 50 tokens d'entrée",
        ],
        "answer": "b",
        "explanation": "max_tokens limite la longueur de la sortie. À 50, la réponse s'arrête en plein "
        "milieu d'une phrase, ce qui la rend inutilisable pour l'extraction structurée.",
    },
    {
        "question": "Cite 2 limites d'un LLM sans RAG pour le recrutement.",
        "choices": [
            "a) Trop cher et trop lent",
            "b) Hallucinations sur les CVs privés + pas de source citée",
            "c) Ne parle pas français + ne connaît pas React",
            "d) Aucune limite",
        ],
        "answer": "b",
        "explanation": "Sans RAG, le LLM invente les réponses (hallucinations) et ne peut pas citer "
        "ses sources. Le RAG (AT03) résoudra ces deux problèmes en injectant les vrais CVs.",
    },
]


def run_checkpoint():
    print("=" * 60)
    print("  Checkpoint Final — AT01 (LLM + Prompts + Output Parsers)")
    print("=" * 60)
    print()

    score = 0
    for i, q in enumerate(QUESTIONS, 1):
        print(f"Question {i}/{len(QUESTIONS)}: {q['question']}")
        for choice in q["choices"]:
            print(f"  {choice}")
        answer = input("\n  Votre réponse (a/b/c/d): ").strip().lower()

        if answer == q["answer"]:
            print(f"  ✓ Correct !")
            score += 1
        else:
            print(f"  ✗ Incorrect. La bonne réponse était '{q['answer']}'.")
            print(f"    {q['explanation']}")
        print()

    print("=" * 60)
    print(f"  Score: {score}/{len(QUESTIONS)}")
    print()

    if score >= 4:
        print("  Excellent ! Prêt pour AT02 (LCEL + Mémoire).")
        print("  → Passez au Bonus pour aller plus loin.")
    elif score >= 3:
        print("  Bien ! Quelques concepts à consolider.")
        print("  → Faites le Sprint pour renforcer les bases.")
    else:
        print("  Concepts à revoir.")
        print("  → Refaites le tronc commun et le carnet de bord.")
    print("=" * 60)

    return 0 if score >= 3 else 1


if __name__ == "__main__":
    sys.exit(run_checkpoint())
