---
title: "Update UniFi routers and gateways now: ten flaws fixed"
date: 2026-12-31T09:04:00+00:00
summary: "Ubiquiti has fixed ten flaws in the software behind its UniFi routers, cameras and storage. One can let someone on the network in without a password."
description: "Ubiquiti has fixed ten UniFi OS flaws, three of them critical. Which routers, gateways, recorders and storage need updating, and to which version."
categories:
  - Vulnerabilities
tags:
  - "Ubiquiti"
  - "UniFi"
  - "CVE-2026-162355"
  - "CVE-2026-162356"
  - "CVE-2026-162357"
sources:
  - name: "Ubiquiti Security Advisory Bulletin 075"
    url: "https://community.ui.com/releases/Security-Advisory-Bulletin-075/b532d872-07a2-4281-aa7a-c276010e5ee6"
  - name: "The Hacker News: UniFi OS flaws"
    url: "https://thehackernews.com/2026/12/ubiquiti-patches-critical.html"
draft: false
---

If your home or office runs on UniFi equipment, check for an update today. Ubiquiti has fixed ten vulnerabilities in UniFi OS, the software that runs its gateways, routers, video recorders and storage devices. Three are rated critical.

There were no reports of attacks using them as of 30 December.

## The critical flaws

- **CVE-2026-162357** (9.0 out of 10) can let someone on the network bypass the login and access the device. It works only under certain conditions, which Ubiquiti has not described.
- **CVE-2026-162355** and **CVE-2026-162356** (both 9.6) let someone with a low-level account obtain sensitive information. That could then be used to change user accounts in a connected directory.

In each case the attacker needs access to the network first. A lesser flaw, CVE-2026-162362, could let someone who already has full control of a device keep it even after a factory reset.

## Which version you need

| Device | Update to |
|---|---|
| Dream Machines, Dream Routers, Dream Wall | 6.1.13 |
| Cloud Gateways, Cloud Keys, Enterprise Firewalls | 6.1.13 |
| Video recorders and network storage | 6.1.13 |
| Express 7 | 5.2.18 |
| Express | 4.0.28 |
| UniFi OS Server | 6.0.27 |

## What to do

1. Update UniFi OS from the console's settings, and confirm the version afterwards.
2. Make sure guests and smart devices cannot reach the management page.
3. Remove old accounts, and check that the remaining ones have only the access they need.
