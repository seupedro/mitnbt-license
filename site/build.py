"""Writes the pages in docs/ from the text of LICENSE. Run it after changing either: python3 site/build.py"""
import html
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
DOCS, URL, REPO = ROOT / "docs", "https://seupedro.github.io/mitnbt-license/", "https://github.com/seupedro/mitnbt-license"
NAMES = ["Google", "Amazon", "Anthropic", "Apple", "Meta", "Microsoft", "NVIDIA", "OpenAI", "Oracle", "SpaceX"]
TOML = 'license = "LicenseRef-MITNBT-1.0"\nlicense-files = ["LICENSE"]'

EN = dict(
    lang="en", path="", up="", other=("pt/", "pt-BR", "Português"),
    title="MIT License without Big Tech: MITNBT-1.0, the MIT + NO US BIG TECH License",
    desc="A software license with the MIT terms for everyone except Google, Amazon, Anthropic, Apple, Meta, Microsoft, NVIDIA, OpenAI, Oracle and SpaceX. Fill in your name and copy it.",
    h1="The MIT license, without US Big\u00a0Tech",
    lead="MITNBT-1.0 lets anyone use, change, share and sell your code, as MIT does. Ten companies get no rights to it:",
    make="Get the license", make_p="Fill in two fields, then put the text in a file called LICENSE in your repository.",
    year="Year", holder="Copyright holder", ph="Your name or company", copy="Copy license", save="Download LICENSE",
    copied="Copied.", missing="Fill in the year and the copyright holder first.", select="Your browser blocked copying. The text is selected: copy it with your keyboard.",
    who="Who can use your code", no="Left out", yes="Everyone else",
    no_l=["Google (Alphabet), Amazon, Anthropic, Apple, Meta, Microsoft, NVIDIA, OpenAI, Oracle, and SpaceX with xAI and X", "Any business one of them controls, such as YouTube, AWS, GitHub or WhatsApp", "Anyone while doing work for them", "Crawlers and training pipelines that serve them"],
    yes_l=["People, startups, universities and every other company, in the United States too", "Customers of the ten, and people who work there, on their own time", "You, with any tools you like, including ones the ten make", "Hosts like GitHub and AWS, only as far as hosting your project needs"],
    meta="Name it in your package", meta_p="It has no official SPDX id. Package tools accept the custom one, LicenseRef-MITNBT-1.0.",
    faq="Questions",
    qa=[("Is this an open source license?", "No. The Open Source Definition doesn't allow leaving out persons or groups, so the right name is source-available. GitHub shows it as “Other”."),
        ("Can I use it for a project that is already MIT?", "Yes, if you hold the copyright to all of it, or everyone who does agrees. Versions you already released stay under MIT for everyone, the ten included."),
        ("Can it be mixed with GPL code?", "No. The GPL doesn't allow extra restrictions like this one. With MIT, BSD or Apache code, keep their notices and apply this license only to your own part."),
        ("Does it stop AI training on my code?", "It gives the ten no permission to train on it, and reserves text and data mining rights under EU law. It can't technically block a crawler, and whether training needs permission is still being argued in court."),
        ("Why these ten companies?", "They are among the largest technology companies in the United States, and the ones building the biggest AI models or the hardware and clouds these run on. The list is fixed for version 1.0. Another list would be a new version."),
        ("How is it different from MITNC, the MIT + NO CLAUDE License?", "MITNC leaves out Anthropic only. This one leaves out Anthropic and nine more. The idea came from there, and the text is its own."),
        ("Would it hold up in court?", "Nobody knows yet. No lawyer has reviewed it, and we don't know of a ruling on a license like it. Ask a lawyer if a lot depends on it."),
        ("Can I change the text?", "Yes. The text of the license is in the public domain (CC0). If you change what it says, give it another name.")],
    foot="Written by", src="Source on GitHub", raw="Plain text", legal="This page is not legal advice. The company names belong to their owners, who have nothing to do with this license.")

PT = dict(
    lang="pt-BR", path="pt/", up="../", other=("../", "en", "English"),
    title="Licença MIT sem Big Tech: MITNBT-1.0, a MIT que exclui as gigantes americanas",
    desc="Licença de software com os termos da MIT para todos, menos Google, Amazon, Anthropic, Apple, Meta, Microsoft, NVIDIA, OpenAI, Oracle e SpaceX. Preencha seu nome e copie.",
    h1="A licença MIT, sem as Big\u00a0Techs americanas",
    lead="Com a MITNBT-1.0, qualquer um pode usar, mudar, compartilhar e vender seu código, como na MIT. Dez empresas não têm direito nenhum sobre ele:",
    make="Pegue a licença", make_p="Preencha dois campos e ponha o texto num arquivo chamado LICENSE no seu repositório. O texto que vale é em inglês.",
    year="Ano", holder="Dono dos direitos", ph="Seu nome ou empresa", copy="Copiar licença", save="Baixar LICENSE",
    copied="Copiada.", missing="Preencha antes o ano e o dono dos direitos.", select="O navegador bloqueou a cópia. O texto está selecionado: copie pelo teclado.",
    who="Quem pode usar seu código", no="Fica de fora", yes="Todo o resto",
    no_l=["Google (Alphabet), Amazon, Anthropic, Apple, Meta, Microsoft, NVIDIA, OpenAI, Oracle e SpaceX, com a xAI e o X", "Qualquer empresa controlada por uma delas, como YouTube, AWS, GitHub ou WhatsApp", "Quem estiver trabalhando para elas", "Robôs de coleta e de treinamento que servem a elas"],
    yes_l=["Pessoas, startups, universidades e todas as outras empresas, inclusive dos Estados Unidos", "Clientes das dez, e quem trabalha nelas, por conta própria", "Você, com as ferramentas que quiser, inclusive as que elas fazem", "Quem hospeda, como GitHub e AWS, só no que a hospedagem do seu projeto precisa"],
    meta="Declare no seu pacote", meta_p="Ela não tem código SPDX oficial. As ferramentas aceitam o personalizado, LicenseRef-MITNBT-1.0.",
    faq="Perguntas",
    qa=[("É uma licença open source?", "Não. A definição de open source não permite deixar pessoas ou grupos de fora. O nome certo é “source-available”, código disponível. O GitHub mostra como “Other”."),
        ("Posso usar num projeto que já é MIT?", "Pode, se você tiver os direitos sobre todo o código, ou se todos os donos concordarem. As versões já lançadas continuam MIT para todo mundo, inclusive para as dez."),
        ("Dá para misturar com código GPL?", "Não. A GPL não permite restrições extras como esta. Com código MIT, BSD ou Apache, mantenha os avisos deles e use esta licença só na sua parte."),
        ("Ela impede que treinem IA com meu código?", "Ela não dá às dez permissão para treinar e reserva os direitos de mineração de texto e dados na lei europeia. Mas não bloqueia um robô na prática, e a Justiça ainda discute se treinar exige permissão."),
        ("Por que essas dez empresas?", "Estão entre as maiores empresas de tecnologia dos Estados Unidos e fazem os maiores modelos de IA, ou o hardware e a nuvem onde eles rodam. A lista é fixa na versão 1.0. Outra lista seria uma versão nova."),
        ("Qual a diferença para a MITNC, a MIT + NO CLAUDE?", "A MITNC deixa de fora só a Anthropic. Esta deixa a Anthropic e mais nove. A ideia veio de lá, e o texto é próprio."),
        ("Ela vale na Justiça?", "Ainda não se sabe. Nenhum advogado revisou, e não conhecemos decisão sobre uma licença assim. Se muita coisa depender disso, fale com um advogado."),
        ("Posso mudar o texto?", "Pode. O texto da licença está em domínio público (CC0). Se mudar o que ele diz, dê outro nome.")],
    foot="Escrita por", src="Código no GitHub", raw="Texto puro", legal="Esta página não é orientação jurídica. Os nomes das empresas são dos donos deles, que não têm relação com esta licença.")


def page(t, text):
    e = html.escape
    lic = e(text).replace("&lt;year&gt;", '<mark class="year">&lt;year&gt;</mark>').replace("&lt;copyright holder&gt;", '<mark class="holder">&lt;copyright holder&gt;</mark>')
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "CreativeWork", "name": "MIT + NO US BIG TECH License", "alternateName": ["MITNBT-1.0", "MIT No Big Tech License"], "version": "1.0",
         "url": URL, "sameAs": REPO, "description": t["desc"], "inLanguage": "en", "datePublished": "2026-12-22",
         "author": {"@type": "Person", "name": "seupedro", "url": "https://github.com/seupedro"}, "license": "https://creativecommons.org/publicdomain/zero/1.0/"},
        {"@type": "FAQPage", "inLanguage": t["lang"], "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in t["qa"]]}]}
    ld = json.dumps(ld, ensure_ascii=False).replace("</", "<\\/")
    li = lambda xs: "".join(f"<li>{e(x)}</li>" for x in xs)
    names = "".join(f'<li style="--i:{i}">{n}</li>' for i, n in enumerate(NAMES))
    qa = "".join(f"<div><dt>{e(q)}</dt><dd>{e(a)}</dd></div>\n" for q, a in t["qa"])
    here = URL + t["path"]
    return f"""<!doctype html>
<html lang="{t['lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(t['title'])}</title>
<meta name="description" content="{e(t['desc'])}">
<link rel="canonical" href="{here}">
<link rel="alternate" hreflang="en" href="{URL}">
<link rel="alternate" hreflang="pt-BR" href="{URL}pt/">
<link rel="alternate" hreflang="x-default" href="{URL}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="MITNBT-1.0">
<meta property="og:title" content="{e(t['h1'])}">
<meta property="og:description" content="{e(t['desc'])}">
<meta property="og:url" content="{here}">
<meta property="og:image" content="{URL}card.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#0e2a3b">
<link rel="icon" href="{t['up']}icon.svg" type="image/svg+xml">
<link rel="preload" href="{t['up']}urbanist.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{t['up']}style.css">
<script type="application/ld+json">{ld}</script>
</head>
<body>
<header><strong>MITNBT-1.0</strong><a href="{REPO}">GitHub</a><a href="{t['other'][0]}" hreflang="{t['other'][1]}" lang="{t['other'][1]}">{t['other'][2]}</a></header>
<main>
<h1>{e(t['h1'])}</h1>
<p class="lead">{e(t['lead'])}</p>
<ul class="struck">{names}</ul>

<section class="maker" id="get">
<div>
<h2>{e(t['make'])}</h2>
<p>{e(t['make_p'])}</p>
<label for="year">{e(t['year'])}</label><input id="year" inputmode="numeric" autocomplete="off">
<label for="holder">{e(t['holder'])}</label><input id="holder" autocomplete="name" placeholder="{e(t['ph'])}">
<div class="actions"><button id="copy" type="button">{e(t['copy'])}</button><a id="save" href="{t['up']}LICENSE.txt" download="LICENSE">{e(t['save'])}</a></div>
<p id="said" role="status" data-copied="{e(t['copied'])}" data-missing="{e(t['missing'])}" data-select="{e(t['select'])}"></p>
</div>
<pre id="license" lang="en" tabindex="0" aria-label="LICENSE">{lic}</pre>
</section>

<section>
<h2>{e(t['who'])}</h2>
<div class="pair"><div><h3>{e(t['no'])}</h3><ul>{li(t['no_l'])}</ul></div><div><h3>{e(t['yes'])}</h3><ul>{li(t['yes_l'])}</ul></div></div>
</section>

<section>
<h2>{e(t['meta'])}</h2>
<p>{e(t['meta_p'])}</p>
<div class="pair"><div><h3>pyproject.toml</h3><pre>{e(TOML)}</pre></div><div><h3>Cargo.toml</h3><pre>license-file = "LICENSE"</pre></div><div><h3>package.json</h3><pre>"license": "SEE LICENSE IN LICENSE"</pre></div></div>
</section>

<section>
<h2>{e(t['faq'])}</h2>
<dl>
{qa}</dl>
</section>
</main>
<footer>
<p>{e(t['foot'])} <a href="https://github.com/seupedro">seupedro</a>. <a href="{REPO}">{e(t['src'])}</a>. <a href="{t['up']}LICENSE.txt">{e(t['raw'])}</a>.</p>
<p>{e(t['legal'])}</p>
</footer>
<script src="{t['up']}license.js" defer></script>
</body>
</html>
"""


if __name__ == "__main__":
    text = (ROOT / "LICENSE").read_text(encoding="utf-8")
    (DOCS / "LICENSE.txt").write_text(text, encoding="utf-8")
    for t in (EN, PT):
        (DOCS / t["path"] / "index.html").write_text(page(t, text), encoding="utf-8")
    urls = "".join(f"<url><loc>{URL}{t['path']}</loc></url>" for t in (EN, PT))
    (DOCS / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n')
    (DOCS / ".nojekyll").write_text("")
