# Public Skills Repository Implementation Plan

> **For Claude:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task.

**Goal:** Publish a sanitized `website-demo-video` skill in a new public GitHub repository.

**Architecture:** Keep each skill in a top-level directory containing its `SKILL.md` and supporting files. Use a bilingual root README as the catalog and installation guide; retain a small local Python verifier for MP4/SRT deliverables.

**Tech Stack:** Markdown, Python 3, FFmpeg/FFprobe, Git, GitHub CLI

---

### Task 1: Create repository documentation

**Files:**
- Create: `README.md`
- Create: `LICENSE`

1. Add a bilingual skill catalog, requirements, installation instructions, and usage notes.
2. Add the MIT License.
3. Check Markdown links and repository paths.

### Task 2: Publish the generic skill

**Files:**
- Create: `website-demo-video/SKILL.md`
- Create: `website-demo-video/scripts/verify.py`

1. Copy the reusable workflow from the local skill.
2. Remove source-project-specific references and internal project details.
3. Preserve the MP4/SRT verification utility.

### Task 3: Verify the public content

**Files:**
- Test: `website-demo-video/scripts/verify.py`

1. Scan for credential patterns and private project terms.
2. Compile the Python verifier.
3. Confirm missing input returns a nonzero status.
4. Generate a short audiovisual MP4 and valid SRT fixture.
5. Run the verifier and expect a successful full decode.

### Task 4: Publish to GitHub

1. Review `git diff` and repository status.
2. Commit the repository contents.
3. Create public repository `Allen-LPL/skills` and push `main`.
4. Verify GitHub reports `PUBLIC` visibility and the expected files.
