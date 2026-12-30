---
title: "W3C breach: flaw in web validator joins exploited list"
date: 2026-12-30T13:59:00+00:00
summary: "The bug used to break into the World Wide Web Consortium is now on the US list of exploited vulnerabilities. Anyone hosting their own copy of the Nu HTML Checker should update it."
description: "Attackers used CVE-2026-161211 in the Nu HTML Checker to breach W3C. What was accessed, who needs to update and what W3C account holders should do."
categories:
  - Data breaches
tags:
  - "W3C"
  - "Nu HTML Checker"
  - "CVE-2026-161211"
  - "CISA KEV"
sources:
  - name: "W3C: security incident of 19-20 December 2026"
    url: "https://www.w3.org/blog/2026/security-incident-of-19-20-december-2026/"
  - name: "Nu HTML Checker security advisory"
    url: "https://github.com/validator/validator/security/advisories/GHSA-h42g-x9f9-rgvr"
  - name: "CISA alert, 29 December 2026"
    url: "https://www.cisa.gov/news-events/alerts/2026/12/29/cisa-adds-four-known-exploited-vulnerabilities-catalog"
draft: false
---

A flaw in the tool that checks whether web pages are written correctly was used to break into the organisation that sets the web's standards. On 29 December, the US cyber security agency CISA added it to its list of vulnerabilities known to be exploited.

The World Wide Web Consortium (W3C) says the attack began on 19 December through its public Nu HTML Checker. Over the next 32 hours, the intruder used SSH keys and passwords found along the way to reach other internal systems. An alert about an unfamiliar access token exposed them on 20 December. W3C found a second, smaller intrusion on 26 December.

## What was accessed

W3C is treating these as exposed:

- account passwords, stored in hashed form
- internal databases, including member and participant records
- some staff and board mailboxes, which were searched for payment and banking terms
- internal documents, support tickets and source code

It says it has checked that its web standards and published documents were not altered, and has seen no evidence so far of the data being misused.

## If you have a W3C account

W3C has reset every password. If you used the same one anywhere else, change it there too. Be suspicious of emails that quote genuine W3C conversations, especially those about payments or bank details.

## If you host the checker yourself

The flaw, CVE-2026-161211, scores 9.8 out of 10. It lets anyone who can reach the checker's web service run commands on the server, without logging in.

1. Update to version 26.12.22 or later.
2. Keep the service away from the internet if you can, and stop it reaching internal systems.
3. If it was exposed before you updated, look for signs of a break-in and replace any keys or passwords stored on that server.

US federal agencies have until 1 January to act. W3C's own HTML validator remains offline until it can run in a more isolated setup.
