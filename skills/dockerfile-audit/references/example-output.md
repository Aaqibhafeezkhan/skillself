1:unpinned-base:Base image must use a version tag or sha256 digest
3:copy-context-before-manifest:Copy dependency manifests before the full build context
4:apt-list-cleanup:Remove /var/lib/apt/lists/* in the same RUN layer
4:apt-no-recommends:apt-get install must use --no-install-recommends in this RUN layer
6:missing-healthcheck:Final image stage has no active HEALTHCHECK instruction
8:add-local-file:Use COPY for local files instead of ADD
10:secret-build-variable:Do not set secret material through ARG or ENV
24:missing-user:Final image stage does not select a non-root runtime user
