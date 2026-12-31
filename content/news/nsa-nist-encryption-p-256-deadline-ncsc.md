---
title: "US sets 2027 cut-off for widely used encryption"
date: 2026-12-31T09:06:00+00:00
summary: "US agencies say discoveries made by AI labs put some common encryption at risk, and have brought forward the dates for replacing it. The UK is keeping its own timetable."
description: "NIST will disallow P-256 and Ed25519 for new use after 2027, citing AI discoveries and quantum computing. What it means for UK organisations."
categories:
  - Policy
tags:
  - "post-quantum cryptography"
  - "NCSC"
  - "NSA"
  - "NIST"
  - "P-256"
  - "Ed25519"
sources:
  - name: "NSA: joint statement, 30 December 2026"
    url: "https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4687735/usg-follow-up-joint-statement-on-post-quantum-cryptography/"
  - name: "NIST: cryptographic transition timelines"
    url: "https://csrc.nist.gov/projects/crypto-transitions/timelines"
  - name: "NCSC statement, 30 December 2026"
    url: "https://www.ncsc.gov.uk/news/statement-on-algorithms-requiring-post-quantum-cryptography-migration"
  - name: "The Hacker News: NSA and CISA urge action"
    url: "https://thehackernews.com/2026/12/nsa-cisa-urge-immediate-action-on-3.html"
draft: false
---

Some of the encryption that protects websites, apps and software updates now has a much shorter life expectancy, at least in the US. The standards body NIST will no longer approve P-256 and Ed25519, two very common types of elliptic curve cryptography, for new signatures or key exchange after 31 December 2027.

Five US agencies, including the NSA and CISA, explained the urgency in a joint statement on 30 December. They say mathematical discoveries by US AI labs pose a risk to some traditional public key cryptography. They have not said what was found or which labs found it.

The statement does not describe an attack on any real system. Earlier in December, the agencies said the advances were not an immediate and widespread threat, and they say that assessment has not changed.

## What needs fixing now

The agencies want three older or more specialised types dealt with immediately:

- DSA signatures
- outdated Diffie-Hellman groups, such as groups 22, 23 and 24 in IKE, which is used by VPNs
- pairing-based elliptic curve cryptography

If you cannot replace them yet, the advice is to add other protection around them.

## The new US dates

| Type | What changes |
|---|---|
| P-256, Ed25519 | Discouraged now, not allowed for new use after 2027 |
| RSA (2048-bit and above), P-384 | Discouraged after 2028, not allowed for new use after 2032 |

Checking existing signatures will still be allowed. These dates control what NIST approves. They become binding only where a law, contract or compliance scheme refers to them.

## What it means in the UK

The National Cyber Security Centre says the US update does not change its advice. Organisations with high-value data, critical systems or complex technology should be working urgently towards its own timetable, which calls for the highest priority work to be finished by 1 January 2031.

UK firms that sell to the US government, or rely on US-certified products, may feel the earlier dates first.

## What to do

1. Search VPN, certificate and signing settings for the three types that need fixing now.
2. List where you use P-256 and Ed25519. Separate systems that create signatures or keys from those that only check them.
3. Start with systems exposed to the internet, data that must stay secret for years, and equipment that is hard to update.
4. Ask suppliers when they will support the replacement standards, ML-KEM and ML-DSA.
