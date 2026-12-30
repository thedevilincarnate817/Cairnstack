---
title: "Ansible Galaxy stays offline after security incident"
date: 2026-12-30T13:30:00+00:00
summary: "The public registry for Ansible automation code has been down since 26 December. Researchers say an intruder ran code on its servers three weeks earlier and reached user tokens."
description: "Ansible Galaxy is offline after a security incident. What is confirmed, what researchers claim, and how to check collections downloaded since 7 December."
categories:
  - Data breaches
tags:
  - "Ansible Galaxy"
  - "Red Hat"
  - "supply chain"
  - "GitHub tokens"
sources:
  - name: "Ansible Community statement"
    url: "https://forum.ansible.com/t/galaxy-ansible-com-currently-down/47041"
  - name: "Lava: technical details of the breach"
    url: "https://lava.security/blog/ansible-galaxy-zero-day-breach"
  - name: "SecurityWeek: Red Hat investigating Ansible Galaxy hack"
    url: "https://www.securityweek.com/red-hat-investigating-ansible-galaxy-hack/"
draft: false
---

Ansible Galaxy, where IT teams download shared automation code, has been offline since 26 December because of a security incident. There is no date for its return.

## What is confirmed

The Ansible Community's leadership says it took the site down, replaced credentials and ended all user sessions while it investigates. It has not said how the incident happened or whether user data was exposed.

## What researchers say

Security firm Lava says it found the break-in on 26 December and reported it to Red Hat the same day. Its account, which Red Hat has not publicly confirmed in full, is based on Galaxy's own public import logs:

- On 7 December, someone uploaded six malicious collections in about 16 minutes.
- Galaxy ran code from those uploads while generating documentation for them. Nobody had to install anything.
- The logs exposed 31 Galaxy API tokens, 62 GitHub user tokens, a production database password and an AWS key pair.

Lava says the attacker had enough access to replace trusted releases, but it does not claim that happened. The names of the uploads suggest a test of the technique.

## What to do

1. List every collection you have downloaded from Galaxy since 7 December, including through build pipelines and internal mirrors.
2. Compare them with copies or checksums from before that date. Galaxy's own check may not help with unsigned collections, because it compares them with Galaxy's copy.
3. If you have ever signed in to Galaxy with GitHub, revoke the "Ansible Galaxy" app in your GitHub settings.
4. Replace any Galaxy API token you use for publishing.
5. Keep build logs and cached files in case you need to investigate.

Lava believes self-hosted Private Automation Hub and Galaxy NG servers are probably affected by the same flaw. Until Red Hat provides a fix, it suggests setting `run_ansible_doc = False` in the importer configuration.
