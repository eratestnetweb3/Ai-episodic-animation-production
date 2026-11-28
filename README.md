# AI Episodic Animation Production Skill

Reusable skill for producing episodic educational animation through Muse with locked character identity, locked voices, storyboard-first planning, dialogue-motion synchronization, natural object interaction, preview approval gates, and frame-by-frame/audio QC.

## Install

Copy `SKILL.md` into the skills directory supported by your AI agent, or add this repository as a skill source if the agent supports GitHub skill installation.

## What it covers

- 360-degree character sheet and identity lock
- voice mapping and speaker separation
- storyboard and story-object map before rendering
- deterministic object interaction: attention → reach → contact → grasp → use → release/put-down
- dry-run synchronization QC
- preview-before-revision workflow
- frame-by-frame and timeline-level audio QC
- optional Telegram command routing for isolated Muse workers

## Safety and privacy

The skill does not contain credentials, cookies, tokens, or private project assets. Do not commit Muse passwords, browser profiles, session cookies, Telegram bot tokens, or private media files.

## Status labels

Use `LOLOS`, `GAGAL`, and `TIDAK DAPAT DIVERIFIKASI` for QC evidence. Do not claim phoneme lip-sync is verified before checking rendered frames.
