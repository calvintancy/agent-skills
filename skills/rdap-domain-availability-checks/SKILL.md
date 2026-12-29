---
name: rdap-domain-availability-checks
description: "Use when screening candidate domains through public RDAP registration records or investigating ambiguous availability results."
---

# Interpret domain registration checks

A domain lookup discloses the queried name. Confirm the names may be submitted externally before querying. Normalize case and internationalized labels, check the registrable domain boundary and preserve the original spelling for review.

Find the appropriate service through the IANA RDAP bootstrap data or the registry's official site. Query its domain endpoint over HTTPS. Check the status, response type and returned domain name. Respect rate limits and avoid collecting personal contact information.

- A matching registration record indicates an existing registration. Review relevant status and event fields. Expiration or a pending lifecycle change alone does not establish availability.
- A registry response indicating no matching object is only a preliminary signal. Reserved names, premium rules and registry restrictions may apply.
- Throttling, unsupported services, access denials, redirects to unrelated pages and transport errors leave the result unresolved. Lack of DNS records is inconclusive.

Record the service, observation time and confidence. Confirm availability through an appropriate registrar if permitted. Registration and any spending require separate authorization.
