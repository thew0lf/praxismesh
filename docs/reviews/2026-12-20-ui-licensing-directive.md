# UI and Licensing Directive Review

| Field | Value |
| --- | --- |
| Review ID | PM-REV-010 |
| Date | 2026-12-20 |
| Reviewed baseline | `e4e3eda890676add9a0d7f1ca1859d97293f360f` |
| Status | Directive incorporated; individual technology evaluations pending |

The owner-supplied PraxisMesh UI Architecture and Open-Source Licensing Directive specifies approved design direction, not approved dependencies. PM-13 previously listed shadcn/ui, Radix and Tailwind as candidates or preferred tools; make frontend selections explicitly conditional and define library-independent design requirements. PM-14 already required version-specific licensing and reciprocal-license review; extend policy to copied source, transitive dependencies, assets, SPDX inventory, SBOM, notices and CI/CD enforcement. No frontend implementation or dependency lockfile was present in the design baseline. No dependency version or license has been approved or verified here.

| ID | Priority | Finding | Disposition |
| --- | --- | --- | --- |
| UI-01 | Medium | Candidate/preference ambiguity and incomplete design-system acceptance | Design addressed in PM-32; evaluate candidates and verify implementation |
| LIC-01 | High | Explicit license policy, asset obligations and enforcement needed | Design addressed in PM-33; verify actual dependency inventory and release gates |

Retain basic-package-first delivery; avoid duplicating libraries, new abstraction frameworks and premature UI selection. Exact version/license comparisons belong to the planned frontend selection and licensing review.

## Related documentation

- [Design system](../UI_DESIGN_SYSTEM.md)
- [License governance](../LICENSE_GOVERNANCE.md)
- [Findings register](../FINDINGS_REGISTER.md)
