---
title: "Citrix breach: what Endpoint Management cloud customers must do"
date: 2026-12-30T13:40:00+00:00
summary: "An attacker copied customer data from Citrix Endpoint Management on Christmas Eve. Citrix wants all cloud customers to replace the credentials they stored there, even if it has not contacted them."
description: "Citrix says an attacker copied customer data from Endpoint Management cloud on 24 December. What was taken and which credentials to replace."
categories:
  - Data breaches
tags:
  - "Citrix"
  - "Citrix Endpoint Management"
  - "XenMobile"
  - "CVE-2026-90436"
  - "Apache Axis"
sources:
  - name: "Citrix notice of security incident"
    url: "https://community.citrix.com/techzone-blogs/110_security-updates/notice-of-security-incident-citrix-endpoint-management-cloud-service-r1675/"
  - name: "Citrix security bulletin CTX697472"
    url: "https://support.citrix.com/support-home/kbsearch/article?articleNumber=CTX697472"
  - name: "The Hacker News: Citrix Endpoint Management breach"
    url: "https://thehackernews.com/2026/12/citrix-says-hacker-stole-customer-data.html"
draft: false
---

Citrix says an intruder broke into the cloud version of Citrix Endpoint Management on 24 December and copied customer data. Organisations use the service, once called XenMobile, to manage staff phones, tablets and laptops.

Some customers were affected, and Citrix says it has told them directly. It has not said how many. Its advice to replace credentials applies to every cloud customer, whether or not they have heard from the company.

## What was taken

It varies by customer, but can include:

- names, email addresses and mobile numbers
- device details, including location history
- directory and gateway settings
- credentials, tokens, certificates and keys stored in the service

Citrix is treating all the credentials and keys held for affected customers as exposed, including the encrypted ones.

## How it happened

The way in was CVE-2026-90436, a known flaw in Apache Axis 1.4, an old software component the service relied on. The flaw was disclosed on 6 November and joined the US list of exploited vulnerabilities on 18 November, more than a month before the break-in.

After taking over one server, the attacker reached service credentials, customer databases and backups. Citrix has since rebuilt the service on new servers and removed the component. It has not named a culprit, and says it has no evidence that its other products were accessed.

## What cloud customers should do

1. Replace API keys and access tokens, including Apple volume purchase and device enrolment tokens.
2. Renew certificates, including the one used for Apple push notifications.
3. Reset Active Directory and Entra ID credentials set up through the service, including the LDAP service account.
4. Change Wi-Fi and VPN passwords sent out in device policies.
5. Look for devices or accounts you do not recognise since 24 December.
6. Warn staff about phishing that uses their name, email address or mobile number.

Work out whether you have your own duty to report. For UK organisations, a notifiable personal data breach must reach the ICO within 72 hours of becoming aware of it.

## If you run XenMobile Server yourself

Your servers were not part of this incident, but they need a patch for the same flaw. The details are in Citrix bulletin CTX697472.
