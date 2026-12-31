---
title: "PaperCut fixes seven flaws after attacks on print servers"
date: 2026-12-30T14:03:00+00:00
lastmod: 2026-12-31T09:06:00+00:00
summary: "Attackers combined up to four PaperCut NG and MF flaws to take over print servers exposed to the internet. Fixes are out, but updating will not remove an intruder who is already in."
description: "PaperCut NG and MF 26.0.8 and 25.0.15 fix seven flaws after attacks on internet-facing print servers. Who is affected and what to check now."
categories:
  - Vulnerabilities
tags:
  - "PaperCut"
  - "CVE-2026-160619"
  - "CVE-2026-160620"
  - "zero-day"
  - "print servers"
sources:
  - name: "CISA Known Exploited Vulnerabilities catalogue"
    url: "https://www.cisa.gov/known-exploited-vulnerabilities-catalog"
  - name: "PaperCut security bulletin, 29 December 2026"
    url: "https://www.papercut.com/kb/Main/papercut-ng-mf-security-bulletin-29-dec-2026/"
  - name: "Tenable: PaperCut zero-day FAQ"
    url: "https://www.tenable.com/blog/frequently-asked-questions-about-papercut-ngmf-zero-day-vulnerabilities"
draft: false
---

PaperCut has released fixes for seven vulnerabilities in its NG and MF print management software, days after warning customers that internet-facing servers were under attack. Every version on Windows, Linux and macOS is affected.

The attacks were targeted and few in number, according to the company. They linked as many as four flaws over several steps to run code on the Application Server, the machine at the centre of a PaperCut installation. PaperCut has not confirmed that all seven flaws were used.

**Update, 31 December:** CISA has added four of the seven to its list of vulnerabilities known to be exploited: CVE-2026-94182, CVE-2026-160616, CVE-2026-160618 and CVE-2026-160619. PaperCut has also published advice for customers on version 24 who cannot upgrade straight away.

## The two most serious flaws

Both score 9.2 out of 10.

- **CVE-2026-160619** affects PaperCut MF. A device integration can process untrusted data, letting an attacker who has managed to plant a file on the server run code.
- **CVE-2026-160620** affects NG and MF. Someone can register a username that PaperCut treats as matching an administrator's, and gain that administrator's rights.

The other five score between 5.9 and 7.5. They cover weak access checks, exposed settings and predictable tokens on release stations.

## Which version to install

| You run | Install |
|---|---|
| 26.x, up to 26.0.7 | 26.0.8 |
| 25.x, up to 25.0.14 | 25.0.15 or 26.0.8 |
| 24.x or older | 26.0.8, as older versions get no fix |

On Linux or macOS, choose 26.0.8. Version 25.0.15 leaves out earlier Print Provider fixes for those systems.

PaperCut Hive, PaperCut Pocket, Mobility Print and Print Deploy are not affected.

## What to do

1. Block access from the internet until you have updated, including through reverse proxies.
2. Update the Application Server, Site Servers and secondary print servers together.
3. Check for signs of a break-in, even on servers you have already updated. Look for unfamiliar or short-lived accounts, new scan actions, unexpected `.jar` files in `server/lib-ext`, and a `server.log` that is missing or cut short.
4. If you find something, rebuild the Application Server and restore a backup from before the suspicious activity.

As of the evening of 30 December in Australia, PaperCut had not confirmed a second wave of attacks, but said it was not treating that as the end of the matter.
