/**
 * Generated UAIX AI Memory Wizard package-handling module.
 * Public factory contract: register(id, factory); factory(scope) -> frozen functions.
 */
(function () {
  "use strict";

  const registry = window.__uaixMemoryWizardModuleRegistry;

  if (!registry || typeof registry.register !== "function") {
    throw new Error("AI Memory Wizard module registry is unavailable.");
  }

  function createPackageHandlingModule(s) {
    if (!s || typeof s !== "object") {
      throw new Error("AI Memory Wizard module scope is unavailable.");
    }

  function buildModel(bundle) {
        const overlay = s.buildOverlay(bundle);
        const scope = s.deckScope();
        const generatedNames = s.generatedFileNames(overlay);

        return {
          model: "uaix.memory_package.model.v2",
          wizard_version: s.payload.version || "uai-ai-memory-wizard@3",
          package: overlay,
          generated_files: generatedNames.map(function (path) {
            return {
              path: path,
              source: "generated:uaix-memory-package@2",
              bytes: 0,
              shown_in_current_deck: s.fileMatchesDeckScope({ path: path }, scope)
            };
          }),
          canonical_files: (bundle.files || []).filter(function (file) {
            return generatedNames.indexOf(file.path) === -1;
          }).map(function (file) {
            return {
              path: file.path,
              template_id: file.template_id,
              source: file.source,
              bytes: file.bytes,
              sha256: file.sha256,
              shown_in_current_deck: s.fileMatchesDeckScope(file, scope)
            };
          })
        };
      }

  function overlayText(bundle) {
        return JSON.stringify(s.buildOverlay(bundle), null, 2) + "\n";
      }

  function modelText(bundle) {
        return JSON.stringify(buildModel(bundle), null, 2) + "\n";
      }

  function advancedPersonaValidatorApi() {
        return window.UAIXAdvancedPersonaValidator && "object" === typeof window.UAIXAdvancedPersonaValidator
          ? window.UAIXAdvancedPersonaValidator
          : null;
      }

  function packageFileEntries(packageFiles) {
        const encoder = new window.TextEncoder();

        return packageFiles.map(function (file) {
          return {
            path: file.path,
            bytes: encoder.encode(String(file.content || ""))
          };
        });
      }

  function duplicatePackagePaths(packageFiles) {
        const seen = Object.create(null);
        const duplicates = Object.create(null);

        packageFiles.forEach(function (file) {
          if (seen[file.path]) {
            duplicates[file.path] = true;
            return;
          }
          seen[file.path] = true;
        });

        return Object.keys(duplicates).sort();
      }

  function preferGeneratedPackageFiles(generatedPackageFiles, canonicalPackageFiles) {
        const generatedPaths = Object.create(null);
        const canonicalPaths = Object.create(null);

        generatedPackageFiles.forEach(function (file) {
          if (!file || !file.path || generatedPaths[file.path]) {
            throw new Error(s.wizardStrings[1766]);
          }
          generatedPaths[file.path] = true;
        });

        return generatedPackageFiles.concat(canonicalPackageFiles.filter(function (file) {
          if (!file || !file.path || canonicalPaths[file.path]) {
            throw new Error(s.wizardStrings[1767]);
          }
          canonicalPaths[file.path] = true;
          return !generatedPaths[file.path];
        }));
      }

  function advancedPersonaReadinessReportPath() {
        return s.oneLine(
          (s.advancedPersonaContract().readinessPolicy || {}).reportPath,
          "reports/advanced-persona-readiness.json"
        );
      }

  async function downloadPackageZip(bundle) {
        const overlay = s.buildOverlay(bundle);
        const generatedPackageFiles = s.generatedFiles(bundle).filter(function (file) {
          return s.isPackageFileEnabled(file) && "string" === typeof file.content && file.path;
        });
        const canonicalPackageFiles = s.decoratedCanonicalFiles(bundle, overlay).filter(function (file) {
          return s.isPackageFileEnabled(file) && "string" === typeof file.content && file.path;
        });
        const advancedPersonaEnabled = !!(
          overlay.advanced_persona_profile
          && overlay.advanced_persona_profile.enabled
        );
        const snapshot = advancedPersonaEnabled
          ? s.advancedPersonaValidationSnapshot(generatedPackageFiles, canonicalPackageFiles, overlay)
          : null;
        const contract = snapshot ? snapshot.contract : null;
        let packageFiles = snapshot ? snapshot.packageFiles : preferGeneratedPackageFiles(generatedPackageFiles, canonicalPackageFiles);
        const duplicatePaths = duplicatePackagePaths(packageFiles);
        const hotDateViolations = s.scanHotMemoryDateFiles(packageFiles);
        let validator = null;
        let preflight = null;

        if (hotDateViolations.length) {
          throw new Error(s.firstHotMemoryDateViolationText(hotDateViolations));
        }

        if (advancedPersonaEnabled) {
          validator = snapshot.validator;

          if (
            !validator
            || "function" !== typeof validator.validateEntries
            || "function" !== typeof validator.parseZip
            || "function" !== typeof validator.validateRoundTrip
          ) {
            throw s.advancedPersonaConformanceError(
              "preflight",
              s.advancedPersonaFailureResult(
                "UAI-AP-FILESET-MISSING",
                "",
                s.wizardStrings[1768]
              )
            );
          }

          if (duplicatePaths.length) {
            throw s.advancedPersonaConformanceError(
              "preflight",
              s.advancedPersonaFailureResult(
                "UAI-AP-FILESET-MISSING",
                duplicatePaths[0],
                "Every exported ZIP path must be unique."
              )
            );
          }

          preflight = snapshot.result;
          if (!preflight.valid) {
            throw s.advancedPersonaConformanceError("preflight", preflight);
          }
          if (
            !preflight.readiness
            || ["activation_ready", "structurally_valid_scaffold"].indexOf(preflight.readiness.state) === -1
          ) {
            throw s.advancedPersonaConformanceError(
              "readiness",
              s.advancedPersonaFailureResult(
                "UAI-AP-FILESET-MISSING",
                "",
                s.wizardStrings[1776]
              )
            );
          }

          const readinessContent = s.advancedPersonaReadinessReportText(preflight, overlay);
          packageFiles = packageFiles.filter(function (file) {
            return file.path !== advancedPersonaReadinessReportPath();
          });
          packageFiles.push({
            path: advancedPersonaReadinessReportPath(),
            source: "generated:advanced-persona-readiness@1",
            bytes: s.byteLength(readinessContent),
            sha256: "",
            content: readinessContent
          });
        }

        const packageEntries = packageFileEntries(packageFiles);
        const packageModule = await s.modules.packageHandling.loadPackageModule();
        const blob = packageModule.createZipBlob(packageEntries, {
          manifestPath: ".uai/exports/manifest.json",
          expectedManifestContent: s.manifestText(bundle, overlay),
          expectedGeneratedPaths: s.generatedFileNames(overlay),
          bundleId: bundle.id
        });

        if (advancedPersonaEnabled) {
          let readbackEntries;
          try {
            readbackEntries = validator.parseZip(await blob.arrayBuffer());
          } catch (error) {
            throw s.advancedPersonaConformanceError(
              "readback",
              s.advancedPersonaFailureResult(
                "UAI-AP-ROUNDTRIP-MISMATCH",
                "",
                s.wizardStrings[1777]
              )
            );
          }

          const readbackValidation = validator.validateEntries(readbackEntries, contract, {
            expectedRoute: s.advancedPersonaCanonicalUpdateUrl()
          });
          if (!readbackValidation.valid) {
            throw s.advancedPersonaConformanceError("readback", readbackValidation);
          }
          if (
            !readbackValidation.readiness
            || JSON.stringify(readbackValidation.readiness) !== JSON.stringify(preflight.readiness)
          ) {
            throw s.advancedPersonaConformanceError(
              "readiness readback",
              s.advancedPersonaFailureResult(
                "UAI-AP-ROUNDTRIP-MISMATCH",
                advancedPersonaReadinessReportPath(),
                s.wizardStrings[1778]
              )
            );
          }

          const roundTrip = validator.validateRoundTrip(packageEntries, readbackEntries, contract);
          if (!roundTrip.valid) {
            throw s.advancedPersonaConformanceError("readback", roundTrip);
          }
        }

        const url = URL.createObjectURL(blob);
        const link = document.createElement("a");

        link.href = url;
        link.download = s.packageSlug() + "-uaix-memory-package.zip";
        document.body.appendChild(link);
        link.click();
        link.remove();

        window.setTimeout(function () {
          URL.revokeObjectURL(url);
        }, 1000);

        return preflight && preflight.readiness ? preflight.readiness : null;
      }

    return Object.freeze({
    buildModel: buildModel,
    overlayText: overlayText,
    modelText: modelText,
    advancedPersonaValidatorApi: advancedPersonaValidatorApi,
    packageFileEntries: packageFileEntries,
    duplicatePackagePaths: duplicatePackagePaths,
    preferGeneratedPackageFiles: preferGeneratedPackageFiles,
    advancedPersonaReadinessReportPath: advancedPersonaReadinessReportPath,
    downloadPackageZip: downloadPackageZip
    });
  }

  registry.register("package-handling", createPackageHandlingModule);
})();
