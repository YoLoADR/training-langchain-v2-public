"""
═══════════════════════════════════════════════════════════════════════════
Atelier 06 — Deep Agents (exercice à compléter)
═══════════════════════════════════════════════════════════════════════════

Objectif : explorer l'architecture Deep Agents 4 couches et simuler
           une conversation de recrutement à travers différentes phases.

5 TODOs (dans l'ordre du GUIDE-ELEVE) :
  1. MINI-LAB : explorer le chargement dynamique des skills (qual_count 0→3→6)
  2. Explorer build_context_prompt (5 combinaisons de contexte)
  3. Créer le Deep Agent avec get_deep_agent()
  4. Simuler 3 conversations avec différents contextes (run_deep_turn)
  5. (Bonus) Explorer le HarnessProfile (tools/middleware exclus)

Lancer :  python ateliers/atelier-06-deep-agents/exercice.py
═══════════════════════════════════════════════════════════════════════════
"""

# ─── Imports déjà fournis ────────────────────────────────────────────────────
from langchain_core.messages import HumanMessage

# TODO 1,2 — importer RecruitmentContext, build_context_prompt, read_skill_for_context
# from hirekit.deep_agent.middleware import RecruitmentContext, build_context_prompt, read_skill_for_context

# TODO 3 — importer get_deep_agent depuis hirekit.deep_agent.recruiter_agent
# from hirekit.deep_agent.recruiter_agent import get_deep_agent

# TODO 4 — importer run_deep_turn depuis hirekit.deep_agent.recruiter_agent
# from hirekit.deep_agent.recruiter_agent import run_deep_turn


def main() -> None:
    print("=== AT06 — Deep Agents ===\n")

    # ─────────────────────────────────────────────────────────────────────────
    # TODO 1 — MINI-LAB : Explorer le chargement dynamique des skills
    # ─────────────────────────────────────────────────────────────────────────
    # Le middleware charge automatiquement le bon SKILL.md selon le contexte.
    # Teste 4 contextes et observe quel skill est chargé.
    #
    # print("=== TODO 1 — MINI-LAB: chargement dynamique des skills ===\n")
    #
    # scenarios = [
    #     ("qual_count=0, stage=new", RecruitmentContext(qual_count=0, stage="new")),
    #     ("qual_count=3, stage=contacted", RecruitmentContext(qual_count=3, stage="contacted")),
    #     ("qual_count=6, stage=contacted", RecruitmentContext(qual_count=6, stage="contacted")),
    #     ("qual_count=6, is_closing=True", RecruitmentContext(qual_count=6, stage="interested", is_closing=True)),
    # ]
    #
    # print(f"{'Contexte':<35} {'SKILL.md chargé':<30}")
    # print("-" * 65)
    # for label, ctx in scenarios:
    #     skill = read_skill_for_context(ctx)
    #     skill_name = "???"
    #     if "phase-first-contact" in skill:
    #         skill_name = "phase-first-contact"
    #     elif "phase-qualification" in skill:
    #         skill_name = "phase-qualification"
    #     elif "phase-reformulation" in skill:
    #         skill_name = "phase-reformulation"
    #     elif "phase-closing" in skill:
    #         skill_name = "phase-closing"
    #     print(f"{label:<35} {skill_name:<30}")
    #
    # print("\n💡 Question: Pourquoi le skill change-t-il automatiquement sans que")
    # print("   tu aies à le spécifier explicitement dans le prompt ?")
    # print("   → Parce que le middleware lit qual_count et stage depuis le")
    # print("     contextSchema et choisit le bon SKILL.md.")
    raise NotImplementedError("TODO 1 — décommenter les imports et le bloc mini-lab")

    # ─────────────────────────────────────────────────────────────────────────
    # TODO 2 — Explorer build_context_prompt (5 combinaisons)
    # ─────────────────────────────────────────────────────────────────────────
    # build_context_prompt() assemble les sections du contexte dynamique :
    # infos candidat, prochaine question, lien, objection, opt-out.
    #
    # print("\n=== TODO 2 — Explorer build_context_prompt ===\n")
    #
    # # Combinaison 1 — Mémoire seule
    # ctx1 = RecruitmentContext(qual_count=0, stage="new", memory_prompt="- Nom: Nathan")
    # print("[1] Mémoire seule:")
    # print(build_context_prompt(ctx1))
    #
    # # Combinaison 2 — Mémoire + prochaine question
    # ctx2 = RecruitmentContext(
    #     qual_count=3, stage="contacted",
    #     memory_prompt="- Nom: Nathan",
    #     next_field="location",
    # )
    # print("\n[2] Mémoire + prochaine question:")
    # print(build_context_prompt(ctx2))
    #
    # # Combinaison 3 — Objection en qualification
    # ctx3 = RecruitmentContext(
    #     qual_count=3, stage="contacted",
    #     objection_key="trop_cher",
    #     objection_tactic="Reformuler la valeur perçue.",
    # )
    # print("\n[3] Objection en qualification:")
    # print(build_context_prompt(ctx3))
    #
    # # Combinaison 4 — Lien fiches de poste
    # ctx4 = RecruitmentContext(qual_count=6, stage="interested", link_being_sent=True)
    # print("\n[4] Lien fiches de poste:")
    # print(build_context_prompt(ctx4))
    #
    # # Combinaison 5 — Refusal (opt-out)
    # ctx5 = RecruitmentContext(
    #     refusal=True,
    #     memory_prompt="- Nom: Nathan",
    #     next_field="experience",
    #     qual_count=3,
    # )
    # print("\n[5] Refusal (opt-out):")
    # print(build_context_prompt(ctx5))
    # print("\n💡 Observation: l'opt-out prend priorité absolue sur tout le reste.")

    # ─────────────────────────────────────────────────────────────────────────
    # TODO 3 — Créer le Deep Agent
    # ─────────────────────────────────────────────────────────────────────────
    # L'agent est un "harness" (cadre) batteries-inclu qui fournit :
    # - systemPrompt (identité + AGENTS.md)
    # - middleware (skills + contexte dynamique via wrap_model_call)
    # - contextSchema (RecruitmentContext Pydantic)
    # - HarnessProfile (tools/middleware exclus)
    #
    # print("\n=== TODO 3 — Créer le Deep Agent ===\n")
    # print("Création du Deep Agent...")
    # agent = get_deep_agent()
    # print(f"✅ Agent créé: {type(agent).__name__}")
    # print(f"   .invoke() disponible: {hasattr(agent, 'invoke')}")

    # ─────────────────────────────────────────────────────────────────────────
    # TODO 4 — Simuler 3 conversations avec différents contextes
    # ─────────────────────────────────────────────────────────────────────────
    # Le Deep Agent reçoit un RecruitmentContext qui contrôle :
    # - quel SKILL.md est chargé (first-contact, qualification, reformulation, closing)
    # - quel contexte dynamique est injecté (infos candidat, prochaine question, etc.)
    #
    # print("\n=== TODO 4 — Simuler 3 conversations ===\n")
    #
    # # Scénario A — Premier contact (qual_count=0)
    # ctx_first = RecruitmentContext(qual_count=0, stage="new")
    # msg_first = [HumanMessage(content="Bonjour, je cherche un job")]
    # reply_first = run_deep_turn("+33600000001", msg_first, ctx_first)
    # print(f"[Premier contact] Réponse: {reply_first[:200]}...")
    #
    # # Scénario B — Qualification (qual_count=3, le candidat a déjà donné 3 infos)
    # ctx_qual = RecruitmentContext(
    #     qual_count=3,
    #     stage="contacted",
    #     memory_prompt="- Nom: Nathan\n- Expérience: aucune\n- Disponibilité: immédiate",
    #     next_field="location",
    # )
    # msg_qual = [HumanMessage(content="Je suis à Paris")]
    # reply_qual = run_deep_turn("+33600000001", msg_qual, ctx_qual)
    # print(f"[Qualification] Réponse: {reply_qual[:200]}...")
    #
    # # Scénario C — Closing (qual_count=6, le candidat est prêt)
    # ctx_close = RecruitmentContext(
    #     qual_count=6,
    #     stage="interested",
    #     is_closing=True,
    #     show_test_and_link=True,
    # )
    # msg_close = [HumanMessage(content="Je suis prêt pour le test")]
    # reply_close = run_deep_turn("+33600000001", msg_close, ctx_close)
    # print(f"[Closing] Réponse: {reply_close[:200]}...")

    # ─────────────────────────────────────────────────────────────────────────
    # TODO 5 (Bonus) — Explorer le HarnessProfile
    # ─────────────────────────────────────────────────────────────────────────
    # Ouvre hirekit/deep_agent/harness_profile.py et lis la fonction
    # register_recruiter_harness_profile().
    #
    # Questions de réflexion :
    # 1. Quels tools sont exclus par le HarnessProfile ?
    #    (Réponse: write_todos, task, ls, read_file, write_file, edit_file, glob, grep, execute)
    # 2. Quels middleware sont exclus ?
    #    (Réponse: SummarizationMiddleware)
    # 3. Pourquoi exclure ces tools/middleware pour un recruteur de conversation ?
    #    (Réponse: l'agent fait de la conversation, pas de la manipulation de fichiers)
    # 4. Que se passerait-il si on réactivait write_todos ?
    #    (Réponse: l'agent pourrait maintenir une todo list, utile pour des tâches longues)
    #
    # print("\n=== TODO 5 (Bonus) — HarnessProfile ===")
    # print("Ouvre hirekit/deep_agent/harness_profile.py et réponds aux questions")
    # print("du docstring ci-dessus.")

    print("\n✅ Tous les TODOs sont validés !")


if __name__ == "__main__":
    main()
