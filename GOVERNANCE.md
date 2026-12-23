# Draft change process

The project maintainers currently steward this proposal. There is no independent standards body or certification program.

1. Propose a change with a problem statement, original definition, example, counterexample, provenance and compatibility impact. Use synthetic data.
2. Check for an existing concept, review license boundaries and distinguish exact matches from partial mappings. Specify direction and inverse wording for relationships.
3. Include matching schema, catalog and test changes with at least one passing and one failing example. Explain how older consumers handle the change.
4. Record the review decision, rationale and unresolved objections. Publish a new version instead of silently changing released meanings. Use patch versions for corrections, minor versions for additive changes and major versions for incompatible changes after 1.0. Consumers of this draft require exact versions.
5. Seek independent implementations, public review and a documented contributor and patent policy before declaring a stable standard.

## Compatibility claims

Report the exact draft version, test suite and supported profile. Distinguish reading, writing and reviewing. Passing the bundled examples demonstrates those cases only. Keep implementation-specific mappings outside the normative catalog. Third-party extensions should use scoped identifiers and provide their own licensing information.
