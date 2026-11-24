# Public Skills Repository Design

## Goal

Create a public GitHub repository at `Allen-LPL/skills` and publish a reusable,
project-neutral version of the local `website-demo-video` skill.

## Repository structure

```text
skills/
├── README.md
├── LICENSE
└── website-demo-video/
    ├── SKILL.md
    └── scripts/
        └── verify.py
```

Planning records live under `docs/plans/`.

## Publishing decisions

- Use a bilingual Chinese/English root README.
- Keep the skill's operational guidance and local verification script.
- Remove the source-project-specific reference, internal paths, business-domain names,
  and assumptions tied to one production.
- Document optional related skills without bundling them.
- Publish under the MIT License.

## Verification

- Scan the public tree for common credential patterns and source-project-specific text.
- Compile `verify.py`.
- Exercise its failure path with nonexistent input files.
- Exercise its success path with a generated MP4 containing video and audio plus
  a valid SRT file.
- Confirm repository visibility and remote files after pushing.
