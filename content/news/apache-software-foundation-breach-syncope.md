---
title: "Apache breached through public demo with admin access"
date: 2026-12-31T09:02:00+00:00
summary: "The Apache Software Foundation says an intruder reached internal systems and backups through a demo of its Syncope software. It does not believe any project code was changed."
description: "An intruder reached Apache Software Foundation systems through a public Syncope demo. What was accessed, and what Syncope users must do now."
categories:
  - Data breaches
tags:
  - "Apache Software Foundation"
  - "Apache Syncope"
  - "CVE-2026-149407"
sources:
  - name: "Apache Software Foundation security notice"
    url: "https://infra.apache.org/blog/security-notice-2026.html"
  - name: "Apache Syncope security advisories"
    url: "https://security.apache.org/projects/syncope/"
  - name: "The Hacker News: Apache breach"
    url: "https://thehackernews.com/2026/12/apache-software-foundation-breached-via.html"
draft: false
---

The Apache Software Foundation, which looks after some of the world's most widely used open source software, has disclosed a breach of its internal systems. The way in was a public demo that gave visitors administrator access so they could try the product.

The demo ran Apache Syncope, which organisations use to manage user accounts. Syncope included a component that let administrators run commands on the server underneath. That gave the intruder a path to some internal systems, backups and the credentials stored on them.

The foundation found the break-in on 8 December and published a notice on 21 December. It has taken the demo down, closed the access routes and replaced credentials that may have been exposed. It has not said whether data was copied or who was responsible.

## Is Apache software safe to use?

The foundation says it does not believe the source code or releases of any project were affected. It has contacted the projects and organisations that need to act, so most users of Apache software have nothing to do.

## If you run Syncope

You do need to act. The same weakness, CVE-2026-149407, affects versions 3.0, 4.0 and 4.1 before 4.1.5.

1. Upgrade to 4.1.5 or 4.2.0. There will be no separate fix for 3.0 or 4.0.
2. After upgrading, check that the ConnId CMD connector file is not in your bundles folder, and delete it if it is.
3. Restart every Syncope Core instance.
4. Read the other advisories. The new versions fix 24 flaws in total, and some need extra steps.

There is a wider lesson here too: treat public demos as hostile. Run them on isolated systems, with no route to anything that matters.
