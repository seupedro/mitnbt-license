# MIT + NO US BIG TECH License (`MITNBT-1.0`)

[![License: MITNBT-1.0](https://img.shields.io/badge/License-MITNBT--1.0-blue.svg)](LICENSE)

**The MIT terms for everyone, except ten US tech giants.**

For people who want to share their work with the world without giving it to the companies that need it least. The text is in [`LICENSE`](LICENSE). The idea comes from the [MIT + NO CLAUDE License](https://github.com/the-shop/mitnc), which leaves out one of the ten.

**[Fill in your name and copy it from the site](https://seupedro.github.io/mitnbt-license/)**, in English or [Portuguese](https://seupedro.github.io/mitnbt-license/pt/).

## Who is left out

| Company | Which includes |
|---|---|
| Alphabet | Google, YouTube, DeepMind |
| Amazon | AWS |
| Anthropic | Claude |
| Apple | |
| Meta | Facebook, Instagram, WhatsApp |
| Microsoft | GitHub, LinkedIn |
| NVIDIA | |
| OpenAI | ChatGPT |
| Oracle | |
| SpaceX | xAI, Grok, X |

So are the businesses they control, whoever is doing work for them, and the crawlers and training pipelines that serve them.

**Everyone else can use it**, in the US too: people, startups, companies, universities. Customers of these ten can use it, and so can their employees on their own time. GitHub, AWS and the like may host it for you, and get no other right by doing so. You can write or run the software with tools these companies make.

The list is fixed for version 1.0. A different list would be a new version, and it wouldn't change what you already licensed.

## Use it

1. Copy [`LICENSE`](LICENSE) into your repository and fill in the year and your name.
2. Name it in your package's metadata. It has no official SPDX id, so use `LicenseRef-MITNBT-1.0`:

   ```toml
   # pyproject.toml
   license = "LicenseRef-MITNBT-1.0"
   license-files = ["LICENSE"]
   ```

   ```toml
   # Cargo.toml, with no "license" key beside it
   license-file = "LICENSE"
   ```

   ```json
   "license": "SEE LICENSE IN LICENSE"
   ```

## Before you do

- **It isn't open source** as the OSI defines it, because the [Open Source Definition](https://opensource.org/osd) doesn't allow leaving out persons or groups. Call it source-available. GitHub shows it as "Other".
- **Use it only for what is yours.** You can't change the license of other people's code, and versions you already released under MIT stay under MIT.
- **It may clash with other licenses.** The GPL, for one, doesn't allow added restrictions like this.
- **No lawyer has reviewed it**, and I don't know of a court that has ruled on one like it.

## Em português

Termos da MIT para todo mundo, menos dez gigantes de tecnologia dos Estados Unidos: Alphabet (Google), Amazon, Anthropic, Apple, Meta, Microsoft, NVIDIA, OpenAI, Oracle e SpaceX (xAI, X), com as empresas que elas controlam. Pessoas, startups, universidades e todas as outras empresas podem usar, inclusive as americanas. Não é "open source" pela definição da OSI e não passou por revisão jurídica.

## This text

You can copy, change and use the text of this license for any purpose, under [CC0](https://creativecommons.org/publicdomain/zero/1.0/). If you change what it says, please give it another name.
