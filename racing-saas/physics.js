(function (root, factory) {
  "use strict";
  const api = factory();
  if (typeof module === "object" && module.exports) {
    module.exports = api;
  } else {
    root.TRTTWorldRacingPhysics = api;
  }
})(typeof globalThis !== "undefined" ? globalThis : this, function () {
  "use strict";

  function collisionResponse(grip) {
    const safeGrip = Number.isFinite(grip) ? Math.max(0, Math.min(100, grip)) : 0;
    return {
      speedLoss: Math.max(12, Math.round(55 - safeGrip * 0.35)),
      drift: Number(Math.max(0.06, 0.18 - safeGrip / 1000).toFixed(3))
    };
  }

  return { collisionResponse };
});
