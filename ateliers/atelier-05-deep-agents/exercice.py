"""
═══════════════════════════════════════════════════════════════════════════
Atelier 05 — Deep Agents (exercice à compléter)
═══════════════════════════════════════════════════════════════════════════

Objectif : comprendre l'architecture 4 couches Deep Agents (identité, AGENTS.md,
           SKILL.md, contextSchema) et comparer l'implémentation maison
           (before_model custom) à l'implémentation native (SkillsMiddleware
           progressive disclosure).

5 TODOs actifs + 3 bonus :
  1. Créer un Deep Agent et inspecter son interface (.invoke)
  2. Mini-lab — faire varier qual_count (0, 3, 6, 7) et observer le SKILL.md chargé
  3. Multi-scénario — tableau 8 combinaisons (qual_count × is_closing × show_test)
  4. Comparer la taille du system prompt entre mode maison et mode natif
  5. Simuler 3 conversations de recrutement (premier contact, qualif, closing)
  Bonus 1 — SubAgent screener : délégation via task()
  Bonus 2 — interrupt_on : human-in-the-loop sur write_file
  Bonus 3 — SummarizationMiddleware (lecture)

Lancer :  python ateliers/atelier-05-deep-agents/exercice.py
═══════════════════════════════════════════════════════════════════════════
"""

# ─── Imports déjà fournis ────────────────────────────────────────────────────
from langchain_core.messages import HumanMessage

# TODO 1 — importer get_deep_agent et run_deep_turn depuis hirekit.deep_agent.recruiter_agent
# from hirekit.deep_agent.recruiter_agent import get_deep_agent, run_deep_turn

# TODO 1 — importer RecruitmentContext, build_context_prompt, read_skill_for_context
# from hirekit.deep_agent.middleware import RecruitmentContext, build_context_prompt, read_skill_for_context

# TODO 5 — importer SCREENER_SUBAGENT (bonus)
# from hirekit.deep_agent.recruiter_agent import SCREENER_SUBAGENT


def main() -> None:
    print("=== AT05 — Deep Agents ===\n")

    # ─── TODO 1 — Créer le Deep Agent ──────────────────────────────────────
    # Hypothèse: get_deep_agent() retourne un agent compilé avec .invoke()
    # Expérience: créer l'agent et inspecter son type
    # Observation: l'agent doit avoir .invoke() et .with_config()
    print("--- TODO 1 — Créer le Deep Agent ---")
    # agent = get_deep_agent()
    # print(f"Type: {type(agent).__name__}")
    # print(f".invoke: {hasattr(agent, 'invoke')}")
    # print(f".with_config: {hasattr(agent, 'with_config')}")
    raise NotImplementedError("TODO 1 — importer et créer le Deep Agent")

    # ─── TODO 2 — Mini-lab: explorer le chargement dynamique des skills ─────
    # Hypothèse: read_skill_for_context() charge un SKILL.md différent selon qual_count
    # Expérience: créer 4 contextes avec qual_count=0,3,6,7 et observer le skill
    # Observation: remplir le tableau ci-dessous
    print("\n--- TODO 2 — Mini-lab: chargement dynamique des skills ---")
    # contexts = [
    #     RecruitmentContext(qual_count=0, stage="new"),
    #     RecruitmentContext(qual_count=3, stage="contacted"),
    #     RecruitmentContext(qual_count=6, stage="contacted"),
    #     RecruitmentContext(qual_count=7, stage="contacted"),
    # ]
    # print(f"{'qual_count':<12} {'SKILL.md chargé':<30}")
    # print("-" * 42)
    # for ctx in contexts:
    #     skill = read_skill_for_context(ctx)
    #     # Extraire le nom du skill depuis le frontmatter YAML (name: ...)
    #     skill_name = "(vide)"
    #     if skill:
    #         for line in skill.split("\n"):
    #             if line.strip().startswith("name:"):
    #                 skill_name = line.split(":", 1)[1].strip()
    #                 break
    #     print(f"{ctx.qual_count:<12} {skill_name:<30}")

    # ─── TODO 3 — Multi-scénario: 8 combinaisons de contexte ──────────────
    # Hypothèse: build_context_prompt() produit des sections différentes selon
    #            qual_count, is_closing, show_test_and_link, refusal
    # Expérience: tester 8 combinaisons et vérifier les sections présentes
    # Observation: remplir le tableau 8 lignes
    print("\n--- TODO 3 — Multi-scénario: 8 combinaisons ---")
    # scenarios = [
    #     ("Premier contact", {"qual_count": 0, "stage": "new"}),
    #     ("Qualification", {"qual_count": 3, "stage": "contacted", "next_field": "experience"}),
    #     ("Qualif+mémoire", {"qual_count": 3, "stage": "contacted", "memory_prompt": "- Nom: Nathan", "next_field": "experience"}),
    #     ("Reformulation", {"qual_count": 6, "stage": "contacted"}),
    #     ("Closing", {"qual_count": 6, "stage": "interested", "is_closing": True}),
    #     ("Closing+test", {"qual_count": 6, "stage": "interested", "is_closing": True, "show_test_and_link": True}),
    #     ("Closing+lien", {"qual_count": 6, "stage": "interested", "is_closing": True, "link_being_sent": True}),
    #     ("Opt-out", {"qual_count": 3, "stage": "contacted", "refusal": True}),
    # ]
    # print(f"{'Scénario':<18} {'Sections présentes':<50}")
    # print("-" * 68)
    # for label, kwargs in scenarios:
    #     ctx = RecruitmentContext(**kwargs)
    #     prompt = build_context_prompt(ctx)
    #     sections = [l.strip('# ').strip() for l in prompt.split('\n') if l.startswith('## ')]
    #     print(f"{label:<18} {', '.join(sections) if sections else '(aucune)':<50}")

    # ─── TODO 4 — Comparer maison vs natif (system prompt) ─────────────────
    # Hypothèse: le mode natif (SkillsMiddleware) injecte les skills différemment
    #            du mode maison (before_model custom)
    # Expérience: créer 2 agents (house vs native) et comparer
    # Note: ce TODO nécessite une clé API (LLM) pour créer l'agent
    print("\n--- TODO 4 — Comparer maison vs natif ---")
    # try:
    #     agent_house = get_deep_agent(use_native_skills=False)
    #     print(f"Agent maison créé: {type(agent_house).__name__}")
    #     agent_native = get_deep_agent(use_native_skills=True)
    #     print(f"Agent natif créé: {type(agent_native).__name__}")
    #     print("→ Les 2 modes existent. Le mode natif utilise SkillsMiddleware")
    #     print("  (progressive disclosure), le mode maison utilise before_model.")
    # except RuntimeError as e:
    #     print(f"  (Nécessite une clé API — skip: {e})")

    # ─── TODO 5 — Simuler 3 conversations de recrutement ────────────────────
    # Hypothèse: la réponse de l'agent change selon le contexte (qual_count, stage)
    # Expérience: appeler run_deep_turn() avec 3 contextes différents
    # Observation: comparer les réponses
    print("\n--- TODO 5 — Simuler 3 conversations ---")
    # try:
    #     # a) Premier contact
    #     reply1 = run_deep_turn(
    #         "phone1",
    #         [HumanMessage(content="Bonjour")],
    #         RecruitmentContext(qual_count=0, stage="new"),
    #     )
    #     print(f"a) Premier contact: {reply1[:100]}...")
    #     # b) Qualification
    #     reply2 = run_deep_turn(
    #         "phone2",
    #         [HumanMessage(content="Je m'appelle Nathan, 3 ans d'XP en Python")],
    #         RecruitmentContext(qual_count=2, stage="contacted", memory_prompt="- Nom: Nathan", next_field="experience"),
    #     )
    #     print(f"b) Qualification: {reply2[:100]}...")
    #     # c) Closing
    #     reply3 = run_deep_turn(
    #         "phone3",
    #         [HumanMessage(content="Je suis intéressé par le poste")],
    #         RecruitmentContext(qual_count=6, stage="interested", is_closing=True, show_test_and_link=True),
    #     )
    #     print(f"c) Closing: {reply3[:100]}...")
    # except RuntimeError as e:
    #     print(f"  (Nécessite une clé API — skip: {e})")

    # ─── Bonus 1 — SubAgent screener ────────────────────────────────────────
    # Le subagent screener est défini dans recruiter_agent.py (SCREENER_SUBAGENT).
    # Inspecte sa description et son system_prompt.
    print("\n--- Bonus 1 — SubAgent screener ---")
    # print(f"Name: {SCREENER_SUBAGENT['name']}")
    # print(f"Description: {SCREENER_SUBAGENT['description']}")
    # print(f"System prompt: {SCREENER_SUBAGENT['system_prompt'][:80]}...")
    # print("→ Le main agent peut l'appeler via l'outil task() de deepagents.")

    # ─── Bonus 2 — interrupt_on (human-in-the-loop) ────────────────────────
    # deepagents supporte interrupt_on={"write_file": True} pour paused avant écriture.
    # Lire la doc: https://reference.langchain.com/python/deepagents/graph/create_deep_agent
    print("\n--- Bonus 2 — interrupt_on (lecture) ---")
    # print("interrupt_on={'write_file': True} met l'agent en pause avant write_file.")
    # print("Utile pour valider une action destructive avant exécution.")
    # print("→ Non exercé ici (nécessite checkpointer + interaction humaine).")

    # ─── Bonus 3 — SummarizationMiddleware ─────────────────────────────────
    # deepagents intègre SummarizationMiddleware (exclu dans notre HarnessProfile).
    # Lire la doc pour comprendre: après N messages, l'agent résume l'historique.
    print("\n--- Bonus 3 — SummarizationMiddleware (lecture) ---")
    # print("SummarizationMiddleware résume l'historique après ~50 messages.")
    # print("Exclu dans notre HarnessProfile (recruteur = conversations courtes).")
    # print("→ Pour l'activer: retirer 'SummarizationMiddleware' de excluded_middleware.")

    print("\n✅ Tous les TODOs sont validés !")


if __name__ == "__main__":
    main()
