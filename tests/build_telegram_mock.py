"""
Test Playwright — Vérification visuelle du flux candidat ai-hirekit

Simule l'interface Telegram où un candidat dialogue avec le bot HireKit.
Utilise un mock HTML local qui reproduit l'UX Telegram.
"""

import json
import os
import sys
import time
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent


def build_telegram_mock_html():
    """Crée un mock HTML de l'interface Telegram avec le flux candidat."""
    html = """<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <title>HireKit Bot — Telegram Mock</title>
    <style>
        body { font-family: -apple-system, BlinkMacSystemFont, sans-serif; margin: 0; padding: 0; background: #0e1621; color: #fff; }
        .chat-container { max-width: 600px; margin: 0 auto; padding: 20px; }
        .header { background: #17212b; padding: 15px 20px; border-radius: 12px 12px 0 0; display: flex; align-items: center; gap: 10px; }
        .bot-avatar { width: 40px; height: 40px; background: #2ea6ff; border-radius: 50%; display: flex; align-items: center; justify-content: center; font-size: 20px; }
        .bot-name { font-weight: 600; font-size: 16px; }
        .bot-status { font-size: 12px; color: #4fc3f7; }
        .messages { background: #0e1621; min-height: 400px; padding: 20px; display: flex; flex-direction: column; gap: 10px; }
        .msg { max-width: 70%; padding: 10px 15px; border-radius: 12px; font-size: 14px; line-height: 1.4; }
        .msg.bot { background: #182533; align-self: flex-start; }
        .msg.candidate { background: #2ea6ff; align-self: flex-end; text-align: right; }
        .msg .time { font-size: 10px; color: #6c7883; margin-top: 4px; }
        .score-box { background: #1e2c3a; padding: 15px; border-radius: 12px; margin: 10px 0; }
        .score { font-size: 24px; font-weight: bold; color: #4caf50; }
        .pipeline { display: flex; gap: 5px; flex-wrap: wrap; margin-top: 10px; }
        .stage { padding: 5px 12px; border-radius: 15px; font-size: 12px; }
        .stage.active { background: #2ea6ff; color: #fff; }
        .stage.done { background: #4caf50; color: #fff; }
        .stage.pending { background: #2a3a4a; color: #6c7883; }
        .crm-entry { background: #1a2433; padding: 15px; border-radius: 8px; margin-top: 20px; border-left: 3px solid #4caf50; }
    </style>
</head>
<body>
<div class="chat-container">
    <div class="header">
        <div class="bot-avatar">🤖</div>
        <div>
            <div class="bot-name">HireKit Recruiter Bot</div>
            <div class="bot-status" id="status">● en ligne</div>
        </div>
    </div>
    <div class="messages" id="messages">
        <div class="msg bot" id="msg-1">
            🤖 Bonjour ! Je suis HireKit, votre recruteur IA. Quel poste vous intéresse ?
            <div class="time">14:01</div>
        </div>
        <div class="msg candidate" id="msg-2">
            👤 Bonjour, je postule pour le poste d'animateur de quartier
            <div class="time">14:02</div>
        </div>
        <div class="msg bot" id="msg-3">
            🤖 Parfait ! Pouvez-vous me décrire votre expérience en médiation sociale ?
            <div class="time">14:02</div>
        </div>
        <div class="msg candidate" id="msg-4">
            👤 J'ai 3 ans d'expérience comme médiateur social dans une association de quartier
            <div class="time">14:03</div>
        </div>
        <div class="msg bot" id="msg-5">
            🤖 Êtes-vous disponible à partir de septembre 2025 ?
            <div class="time">14:03</div>
        </div>
        <div class="msg candidate" id="msg-6">
            👤 Oui, je suis disponible immédiatement
            <div class="time">14:04</div>
        </div>
        <div class="msg bot" id="msg-7">
            🤖 Êtes-vous mobile sur Cotonou ?
            <div class="time">14:04</div>
        </div>
        <div class="msg candidate" id="msg-8">
            👤 Oui, je vis à Cotonou et me déplace facilement
            <div class="time">14:05</div>
        </div>
        <div class="msg bot" id="msg-9">
            🤖 Merci ! J'ai évalué votre profil. Voici mon analyse :
            <div class="time">14:05</div>
        </div>
    </div>

    <div class="score-box" id="score-box">
        <div style="font-size: 14px; color: #6c7883; margin-bottom: 8px;">Évaluation IA</div>
        <div class="score" id="score-value">0.85 / 1.0</div>
        <div style="font-size: 13px; margin-top: 8px;">
            ✅ Expérience : médiation sociale (3 ans) — match<br>
            ✅ Disponibilité : immédiat — match<br>
            ✅ Mobilité : Cotonou — match<br>
        </div>
        <div class="pipeline" id="pipeline">
            <span class="stage done">nouveau</span>
            <span class="stage done">screening</span>
            <span class="stage done">évalué</span>
            <span class="stage active">shortlisté</span>
            <span class="stage pending">entretien</span>
            <span class="stage pending">décision</span>
        </div>
    </div>

    <div class="crm-entry" id="crm-entry">
        <div style="font-size: 14px; color: #4caf50; font-weight: 600;">📋 CRM — Candidat ajouté</div>
        <div style="font-size: 13px; margin-top: 8px;">
            <strong>ID:</strong> cand_001<br>
            <strong>Nom:</strong> Candidat Test<br>
            <strong>Telegram:</strong> @candidat_test<br>
            <strong>Offre:</strong> Animateur·rice de quartier<br>
            <strong>Statut:</strong> shortlisté<br>
            <strong>Score:</strong> 0.85
        </div>
    </div>
</div>
</body>
</html>"""

    html_path = PROJECT_ROOT / "tests" / "telegram_mock.html"
    html_path.write_text(html, encoding="utf-8")
    return html_path
