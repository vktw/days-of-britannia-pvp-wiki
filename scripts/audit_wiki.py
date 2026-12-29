import re
import sys
import unicodedata
from pathlib import Path

from audit_parity import audit as audit_parity

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"

BASELINE_PATHS = {
    "arena.md", "comandos.md", "index.md", "patches.md", "personagem.md",
    "proximo-patch.md", "sistemas-desativados.md", "primeiros-passos/dob-razor.md",
    "assets/favicon.png",
    "assets/logo.png", "stylesheets/extra.css", "combate/armor-parrying.md",
    "combate/cura-recursos.md", "combate/exemplos-dano.md", "combate/magery.md",
    "combate/melee-archery.md", "combate/poison.md", "sistemas/pvm-mastery.md",
    "itens/recompensas-pvm.md", "sistemas/achievements.md", "mundo/nujelm.md",
}

REQUIRED_HEADINGS = {
    "arena.md": ["# Arena", "## Arenas disponíveis", "## PvP Trainer"],
    "primeiros-passos/dob-razor.md": [
        "# DoB Razor", "## Funções reutilizáveis", "## Compatibilidade e diagnóstico",
    ],
    "comandos.md": [
        "# Comandos de jogador", "## `.arena`",
        "## `.achievements`",
        "## `.options`",
        "## `.patchnotes`", "## `.pvp`", "## `.skillcheck`", "## `.help`",
        "## `.store`",
    ],
    "personagem.md": ["# Personagem", "## Base inicial", "## Stats e buffs", "## Raça"],
    "combate/magery.md": ["# Magery", "## Conteúdo consolidado"],
    "combate/melee-archery.md": ["# Melee e Archery", "## Conteúdo consolidado"],
    "combate/armor-parrying.md": ["# Armor e Parrying", "## Conteúdo consolidado"],
    "combate/cura-recursos.md": ["# Cura e recursos", "## Conteúdo consolidado"],
    "combate/exemplos-dano.md": ["# Exemplos de dano", "## Conteúdo consolidado"],
    "combate/poison.md": ["# Poison", "## Conteúdo consolidado"],
    "combate/invisibilidade.md": ["# Invisibilidade e Detect Hidden", "## Conteúdo consolidado"],
    "patches.md": ["# Patch notes", "## 3.5.0 · Maré Gelada e Familiares", "## 3.4.0 · A Guerra do Pântano", "## 3.3.0 · A Garra Vermelha", "## 3.2.0 · Familiares de todas as escolas", "## 3.1.1 · Correções do 3.1", "## 3.1.0 · Conta Protegida", "## 3.0.0 · Vinculum", "## 2.11.0 · Maestrias Lendárias e correções", "## 2.10.1 · Armor Kits e o Baú de Recursos", "## 2.9.0 · DoB Companion", "## 2.8.0 · Tempestas, Mors e o Chamado da Podridão", "## 2.7.1 · Sacrifício", "## 2.6.0 · A procriação das montarias raras", "## 2.7.0 · Fire e Ice: Vharaxis e Skjoldra", "## 2.5.0 · O Hall of Echoes", "## 2.4.0 · Camadas de conhecimento e Livro de Mapas", "## 2.3.0 · Skills, ofícios e montarias", "## 2.2.0 · Leilão e encomendas", "## 2.1.0 · A Caçada Selvagem", "## 2.0.0 · Os Arcanos", "## 1.3.0 · A Caçada Selvagem", "## 1.2.0 · Daily Dungeon e criaturas", "## 1.1.0 · Testes DoB nos Baús do Tesouro", "## 1.0.0 · Grupos de Slayer e Mapas do Tesouro", "## 0.53.0 · Free-for-All, montarias raras e arena", "## 0.52.0 · Discord e arena gratuita", "## 0.51.0 · Bonsais", "## 0.50.0 · Orc Warlord e Kharag", "## 0.49.0 · Ressurreição com Bandagens", "## 0.48.0 · Alchemy Lab Público", "## 0.47.0 · A Temporada das Bruxas", "## 0.46.2 · Estabilidade do servidor", "## 0.46.1 · Correção de picos de ping", "## 0.46.0 · Seis Great Harts raros", "## 0.45.1 · Coleta e reparos", "## 0.45.0 · Casas, crafting e exploração", "## 0.44.0 · Modry, ofícios e PvP", "## 0.23.0", "## 0.22.1", "## 0.22.0", "## 0.21.1", "## 0.20.0", "## 0.19.0", "## 0.18.4", "## 0.18.3", "## 0.18.1", "## 0.18.0", "## 0.17.2", "## 0.17.0", "## 0.16.0", "## 0.15.0", "## 0.14.1", "## 0.14.0", "## 0.13.1", "## 0.13.0", "## 0.12.0", "## 0.11.5", "## 0.11.4", "## 0.11.3", "## 0.11.1", "## 0.11.0", "## 0.10.3", "## 0.10.2", "## 0.10.1", "## 0.10.0", "## 0.9.12", "## 0.9.8", "## 0.9.6", "## 0.9.2", "## 0.7.0", "## 0.1.0"],
    "proximo-patch.md": ["# Próximo Patch Planejado"],
    "sistemas-desativados.md": ["# Sistemas desativados"],
    "mundo/threat-rating.md": ["# Threat Rating", "## Exemplos da escala"],
    "mundo/threat-inventory.md": ["# Como consultar Threat"],
    "sistemas/pvm-mastery.md": ["# Maestria PvM", "## Progressão e pontos", "## Scrolls of Knowledge"],
    "sistemas/achievements.md": ["# Achievements", "## Primeiro acesso", "## Trilha inicial", "## Catálogo de atividades", "## Limites"],
    "mundo/nujelm.md": ["# Nujelm Safe Haven", "## Proteção do Safe Haven", "## Retornos e Arena"],
    "itens/recompensas-pvm.md": ["# Recompensas PvM", "## Loot Packs", "## Joias mágicas", "## Amuletos de skill"],
}

REQUIRED_LIVE_CLAIMS = {
    "patches.md": ["Correções de equipamento e kit PvP", "Dois cliques em um Spellbook"],
    "personagem.md": ["primeiro personagem elegível por IP"],
    "primeiros-passos/personagem-inicial.md": ["primeiro personagem elegível por IP"],
    "mundo/index.md": ["Felucca é a única faceta pública"],
    "mundo/mapas-viagem.md": ["Trammel não é uma faceta pública"],
    "itens/armas.md": ["não determinam a compatibilidade da arma com poison"],
    "mundo/threat-rating.md": ["Neira | Legendary", "Harrower | Mythic"],
    "mundo/threat-inventory.md": ["classificação visível no jogo"],
    "sistemas/pvm-mastery.md": ["Status: 0.45.0", "até cinco Maestrias ativas", "Summoner's Bond"],
    "sistemas/achievements.md": ["`.achievements`", "100 XP de Maestria PvM", "Status: 0.42.0"],
    "mundo/nujelm.md": ["Safe Haven oficial", "3767,1296,0", "Qualquer início de spellcasting", "Status: 0.40.0"],
    "primeiros-passos/newcomer.md": ["100% adicionais de experiência de Maestria PvM", "retorna automaticamente a Nujelm"],
    "comandos.md": ["## `.achievements`", "## `.options`"],
    "itens/recompensas-pvm.md": ["Eyes of Newt", "100% adicionais de", "Status: 0.43.0"],
    "itens/consumiveis.md": ["Dragon Blood Clothing Dye", "DoB Tools no 0.42.0", "Status: 0.45.1"],
    "mundo/cidades-guards.md": ["X=1130..1261", "X=4399..4458", "Serpent's Hold", "Status: 1.3.0"],
}

FORBIDDEN_LIVE_CLAIMS = {
    "mundo/index.md": ["Britannia utiliza Felucca e Trammel"],
    "mundo/mapas-viagem.md": ["Trammel utiliza regras de combate equivalentes"],
    "itens/armas.md": ["definição possui Infectious Strike"],
    "mundo/threat-rating.md": ["perfis fixos", "12.950", "15.650"],
    "mundo/threat-inventory.md": ["Âncora fixa", "Perfil fixo"],
    "sistemas/pvm-mastery.md": ["floor(MaxHits", "Cada 8.000 MaxHits", "log persistente"],
    "proximo-patch.md": ["floor(MaxHits", "chance residual exata"],
}

SUPPORTED_BRACKET_COMMANDS = {"`[rareevents`"}


def anchors(text):
    result = set()
    for heading in re.findall(r"^#{1,6}\s+(.+?)\s*$", text, re.M):
        value = re.sub(r"[`*_]", "", heading).strip().lower()
        # O MkDocs gera os ids sem acentos (toc.slugify).
        value = unicodedata.normalize("NFKD", value).encode("ascii", "ignore").decode("ascii")
        value = re.sub(r"[^\w\s-]", "", value)
        result.add(re.sub(r"[\s-]+", "-", value).strip("-"))
    return result


def main():
    errors = []
    compatibility_command_pattern = re.compile(r"`\[[^`\r\n]*`")
    command_pattern = re.compile(r"`(\.[a-z][a-z0-9]*)`", re.I)
    for relative in sorted(BASELINE_PATHS):
        if not (DOCS / relative).is_file():
            errors.append(f"baseline path missing: {relative}")

    for relative, headings in REQUIRED_HEADINGS.items():
        text = (DOCS / relative).read_text(encoding="utf-8-sig")
        for heading in headings:
            if heading not in text:
                errors.append(f"baseline heading missing: {relative}: {heading}")

    for relative, claims in REQUIRED_LIVE_CLAIMS.items():
        text = (DOCS / relative).read_text(encoding="utf-8-sig")
        for claim in claims:
            if claim not in text:
                errors.append(f"required live claim missing: {relative}: {claim}")

    for relative, claims in FORBIDDEN_LIVE_CLAIMS.items():
        text = (DOCS / relative).read_text(encoding="utf-8-sig")
        for claim in claims:
            if claim in text:
                errors.append(f"stale live claim exposed: {relative}: {claim}")

    portuguese_pages = [
        page for page in DOCS.rglob("*.md") if not page.name.endswith(".en.md")
    ]
    for page in portuguese_pages:
        english_page = page.with_name(f"{page.stem}.en.md")
        relative = page.relative_to(DOCS)
        if not english_page.is_file():
            errors.append(f"English translation missing: {relative}")
            continue
        source_text = page.read_text(encoding="utf-8-sig")
        english_text = english_page.read_text(encoding="utf-8-sig")
        if page.name != "index.md" and len(re.findall(r"^# ", english_text, re.M)) != 1:
            errors.append(f"English translation must have one H1: {english_page.relative_to(DOCS)}")
        if re.search(r"^#{2,6}[^#\s]", english_text, re.M):
            errors.append(f"English heading missing space: {english_page.relative_to(DOCS)}")
        if "DOBTOKEN" in english_text or "DOB TOKEN" in english_text:
            errors.append(f"translation placeholder exposed: {english_page.relative_to(DOCS)}")
        if set(command_pattern.findall(source_text)) != set(command_pattern.findall(english_text)):
            errors.append(f"player command changed in translation: {english_page.relative_to(DOCS)}")

    link_pattern = re.compile(r"(?<!!)\[[^\]]+\]\(([^)]+)\)")
    for page in DOCS.rglob("*.md"):
        text = page.read_text(encoding="utf-8-sig")
        for command in compatibility_command_pattern.findall(text):
            if command not in SUPPORTED_BRACKET_COMMANDS:
                errors.append(
                    f"compatibility command exposed: {page.relative_to(DOCS)}: {command}"
                )
        for target in link_pattern.findall(text):
            if target.startswith(("http://", "https://", "mailto:")):
                continue
            path_part, _, fragment = target.partition("#")
            destination = (page.parent / path_part).resolve() if path_part else page.resolve()
            if not destination.is_file():
                errors.append(f"broken link: {page.relative_to(DOCS)} -> {target}")
                continue
            if fragment and destination.suffix.lower() == ".md":
                target_text = destination.read_text(encoding="utf-8-sig")
                if fragment not in anchors(target_text):
                    errors.append(f"broken anchor: {page.relative_to(DOCS)} -> {target}")

    if errors:
        print("\n".join(errors))
        return 1
    errors.extend(audit_parity())
    if errors:
        print("\n".join(errors))
        return 1
    print(
        f"wiki audit passed: {len(BASELINE_PATHS)} baseline paths preserved; "
        f"{len(portuguese_pages)} English translations present"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
