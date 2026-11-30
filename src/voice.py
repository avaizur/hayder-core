"""
Hayder Voice Assistant & Public Web Route Handler.

Provides the polished, human-like voice experience for Hayder by Xorwia:
"Your day, prepared. You stay in control."
Trust line: "Hayder prepares; you approve."

Voice visual states:
- idle = gentle breathing
- listening = subtle pulse
- thinking = soft orbit
- speaking = rhythmic pulse
- reconnect/error = calm clear state

Preserves existing Phase 1 voice functionality and backend routing contracts.
Dispatches public website routes to web.py.
"""

import json
import os
import web

DEFAULT_COGNITO_DOMAIN = "https://hayder-auth-placeholder.auth.eu-west-2.amazoncognito.com"
DEFAULT_COGNITO_CLIENT_ID = "COGNITO_CLIENT_ID_PLACEHOLDER"


def get_cognito_auth_config():
    domain = (os.environ.get("COGNITO_DOMAIN") or DEFAULT_COGNITO_DOMAIN).strip().rstrip("/")
    client_id = (os.environ.get("COGNITO_CLIENT_ID") or DEFAULT_COGNITO_CLIENT_ID).strip()
    return {
        "cognito_domain": domain,
        "cognito_client_id": client_id,
    }


def render_voice_page(base_path=""):
    auth_cfg = get_cognito_auth_config()
    cognito_domain_js = json.dumps(auth_cfg["cognito_domain"])
    cognito_client_id_js = json.dumps(auth_cfg["cognito_client_id"])
    normalized_base = web.normalize_base_path(base_path)
    base_path_js = json.dumps(normalized_base)
    pricing_href = web.prefixed_path("/pricing", normalized_base)
    html = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Hayder Voice Assistant — Hayder by Xorwia</title>
<meta name="description" content="Hayder Voice Assistant: Speak or type naturally with guaranteed human approval before sensitive actions.">
<style>
""" + web.SHARED_CSS + r"""

/* Voice-specific Layout & Overrides */
.voice-shell {
    max-width: 720px;
    margin: 40px auto 60px;
    padding: 0 20px;
}

.voice-header-center {
    text-align: center;
    margin-bottom: 28px;
}

.voice-brand-title {
    font-size: 32px;
    font-weight: 700;
    letter-spacing: -0.01em;
    color: var(--text-primary);
    margin-bottom: 6px;
}

.voice-subtitle {
    color: var(--text-secondary);
    font-size: 15px;
}

/* Violet-led Orbital Core & 5 Polished Visual States:
   - idle = gentle breathing
   - listening = subtle pulse
   - thinking = soft orbit
   - speaking = rhythmic pulse
   - reconnect/error = calm clear state
*/
.core {
    width: 96px;
    height: 96px;
    margin: 24px auto 32px;
    border-radius: 50%;
    border: 2px solid var(--border-subtle);
    background: #ffffff;
    display: flex;
    align-items: center;
    justify-content: center;
    position: relative;
    box-shadow: 0 2px 8px rgba(0,0,0,0.04);
    transition: border-color 0.3s ease, box-shadow 0.3s ease;
}

.core-pulse-ring {
    position: absolute;
    width: 100%;
    height: 100%;
    border-radius: 50%;
    border: 2px solid var(--pulse-violet);
    opacity: 0.18;
    pointer-events: none;
    animation: gentle-breathing 4s ease-in-out infinite;
    transition: border-color 0.3s ease, opacity 0.3s ease;
}

/* 1. Idle: gentle breathing */
.core.idle,
.core:not(.listening):not(.thinking):not(.speaking):not(.reconnect):not(.error) {
    border-color: rgba(124, 58, 237, 0.25);
    box-shadow: 0 2px 12px rgba(124, 58, 237, 0.06);
}
.core.idle .core-pulse-ring,
.core:not(.listening):not(.thinking):not(.speaking):not(.reconnect):not(.error) .core-pulse-ring {
    animation: gentle-breathing 4s ease-in-out infinite;
    border: 2px solid var(--pulse-violet);
    opacity: 0.22;
}

/* 2. Listening: subtle pulse */
.core.listening {
    border-color: var(--hayder-blue);
    box-shadow: 0 0 0 4px rgba(37, 99, 235, 0.14);
}
.core.listening .core-pulse-ring {
    animation: subtle-pulse 1.6s ease-in-out infinite;
    border: 2px solid var(--pulse-cyan);
    opacity: 0.5;
}

/* 3. Thinking: soft orbit */
.core.thinking {
    border-color: var(--pulse-violet);
    box-shadow: 0 0 0 4px rgba(124, 58, 237, 0.14);
}
.core.thinking .core-pulse-ring {
    animation: soft-orbit 2.4s linear infinite;
    border: 2px dashed var(--pulse-violet);
    border-top-color: #7c3aed;
    border-right-color: #2563eb;
    border-bottom-color: #0d9488;
    border-left-color: rgba(124, 58, 237, 0.2);
    opacity: 0.75;
}

/* 4. Speaking: rhythmic pulse */
.core.speaking {
    border-color: var(--pulse-cyan);
    box-shadow: 0 0 0 4px rgba(0, 172, 193, 0.16);
}
.core.speaking .core-pulse-ring {
    animation: rhythmic-pulse 1.4s ease-in-out infinite;
    border: 2px solid var(--hayder-blue);
    opacity: 0.55;
}

/* 5. Reconnect Required: calm clear state */
.core.reconnect {
    border-color: var(--pulse-amber);
    box-shadow: 0 0 0 3px rgba(245, 158, 11, 0.18);
}
.core.reconnect .core-pulse-ring {
    border: 2px solid var(--pulse-amber);
    animation: none;
    opacity: 0.45;
}

/* 6. Error: calm clear state */
.core.error {
    border-color: var(--pulse-rose);
    box-shadow: 0 0 0 3px rgba(239, 68, 68, 0.18);
}
.core.error .core-pulse-ring {
    border: 2px solid var(--pulse-rose);
    animation: none;
    opacity: 0.45;
}

@keyframes gentle-breathing {
    0%, 100% { transform: scale(0.96); opacity: 0.15; }
    50% { transform: scale(1.06); opacity: 0.35; }
}

@keyframes subtle-pulse {
    0%, 100% { transform: scale(0.98); opacity: 0.2; }
    50% { transform: scale(1.14); opacity: 0.5; }
}

@keyframes soft-orbit {
    from { transform: rotate(0deg); }
    to { transform: rotate(360deg); }
}

@keyframes rhythmic-pulse {
    0%, 100% { transform: scale(0.96); opacity: 0.2; }
    25% { transform: scale(1.18); opacity: 0.6; }
    50% { transform: scale(1.02); opacity: 0.3; }
    75% { transform: scale(1.12); opacity: 0.5; }
}

/* Legacy keyframe aliases */
@keyframes breathe {
    0%, 100% { transform: scale(0.96); opacity: 0.15; }
    50% { transform: scale(1.06); opacity: 0.35; }
}

@keyframes listening-pulse {
    0%, 100% { transform: scale(0.98); opacity: 0.2; }
    50% { transform: scale(1.14); opacity: 0.5; }
}

@keyframes thinking-spin {
    from { transform: rotate(0deg); }
    to { transform: rotate(360deg); }
}

@keyframes speaking-wave {
    0%, 100% { transform: scale(0.96); opacity: 0.2; }
    25% { transform: scale(1.18); opacity: 0.6; }
    50% { transform: scale(1.02); opacity: 0.3; }
    75% { transform: scale(1.12); opacity: 0.5; }
}

/* Form Inputs & Buttons */
input, textarea {
    width: 100%;
    box-sizing: border-box;
    padding: 13px 16px;
    margin-top: 10px;
    margin-bottom: 12px;
    border-radius: 10px;
    border: 1px solid var(--border-strong);
    background: #ffffff;
    color: var(--text-primary);
    font-family: inherit;
    font-size: 15px;
    outline: none;
    transition: border-color 0.15s ease, box-shadow 0.15s ease;
}

input:focus, textarea:focus {
    border-color: var(--hayder-blue);
    box-shadow: 0 0 0 3px rgba(37, 99, 235, 0.15);
}

textarea {
    resize: vertical;
    min-height: 80px;
}

button {
    width: 100%;
    padding: 13px 18px;
    margin-top: 10px;
    border: 0;
    border-radius: 8px;
    cursor: pointer;
    font-family: inherit;
    font-size: 15px;
    font-weight: 500;
    transition: all 0.15s ease;
    display: inline-flex;
    align-items: center;
    justify-content: center;
    gap: 8px;
}

.primary {
    background: var(--primary-button);
    color: #ffffff;
}
.primary:hover {
    background: var(--primary-button-hover);
}

.voice {
    background: var(--hayder-blue);
    color: #ffffff;
}
.voice:hover {
    background: #1d4ed8;
}
.voice.recording {
    background: #ea4335;
    animation: mic-pulse 1s infinite alternate;
}

@keyframes mic-pulse {
    from { opacity: 0.9; }
    to { opacity: 1; transform: scale(1.01); }
}

.secondary {
    background: #ffffff;
    color: var(--text-primary);
    border: 1px solid var(--border-strong);
}
.secondary:hover {
    background: var(--bg-surface);
    border-color: var(--text-primary);
}

.danger {
    background: #fee2e2;
    color: #991b1b;
    border: 1px solid #fecdd3;
}
.danger:hover {
    background: #fecaca;
}

.hidden {
    display: none !important;
}

/* Status & Conversation Bubbles */
#status {
    margin-top: 18px;
    padding: 10px 14px;
    border-radius: 8px;
    background: var(--bg-surface);
    border: 1px solid var(--border-subtle);
    font-size: 14px;
    color: var(--text-secondary);
    font-weight: 500;
    text-align: center;
}

#heard,
#reply {
    margin-top: 16px;
    padding: 16px;
    border-radius: 12px;
    font-size: 15px;
    line-height: 1.55;
    white-space: pre-wrap;
    word-break: break-word;
}

#heard {
    background: #f1f5f9;
    color: var(--text-primary);
    border-left: 3px solid var(--text-light);
}

#reply {
    background: #eff6ff;
    color: #1e3a8a;
    border-left: 3px solid var(--hayder-blue);
}

#loginStatus {
    margin-top: 12px;
    font-size: 14px;
    color: var(--pulse-rose);
    text-align: center;
}

.reconnect-banner {
    background: #fffbeb;
    border: 1px solid #fcd34d;
    color: #92400e;
    padding: 14px 18px;
    border-radius: 10px;
    margin-bottom: 20px;
    font-size: 14px;
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 12px;
}

.reconnect-btn {
    background: #f59e0b;
    color: #ffffff;
    padding: 6px 14px;
    border-radius: 6px;
    font-size: 13px;
    font-weight: 600;
    cursor: pointer;
    border: none;
    white-space: nowrap;
    width: auto;
    margin-top: 0;
}
</style>
</head>

<body>

""" + web.render_header(current_path="/voice", base_path=normalized_base) + r"""

<main class="main-content">
<div class="voice-shell">

  <div class="voice-header-center">
    <h1 class="voice-brand-title">HAYDER</h1>
    <div class="voice-subtitle">
      Hayder by Xorwia &middot; Your day, prepared. You stay in control.
    </div>
    <div style="font-size: 14px; font-weight: 600; color: var(--pulse-violet); margin-top: 6px;">
      Hayder prepares; you approve.
    </div>
  </div>

  <div id="core" class="core idle">
    <div class="core-pulse-ring"></div>
    """ + web.render_logo_svg(36, 36) + r"""
  </div>

  <div id="reconnectBanner" class="reconnect-banner hidden">
    <span>⚠️ Google reconnection required to access Gmail &amp; Calendar.</span>
    <button id="reconnectBannerBtn" class="reconnect-btn">Reconnect Google</button>
  </div>

  <!-- Sign In Card -->
  <div id="loginCard" class="card">
    <h2 style="font-size: 20px; font-weight: 600; color: var(--text-primary); margin-bottom: 6px;">Sign in</h2>
    <p style="font-size: 14px; color: var(--text-secondary); margin-bottom: 12px;">Sign in to your Hayder account to speak or command.</p>

    <div id="checkoutNotice" class="hidden" style="margin-bottom: 14px; padding: 12px 14px; border-radius: 10px; background: #eff6ff; border: 1px solid #bfdbfe; color: #1e3a8a; font-size: 13px; display: flex; align-items: center; justify-content: space-between; gap: 10px;">
      <span id="checkoutNoticeText"></span>
      <button id="cancelPendingCheckoutBtn" type="button" class="secondary" style="width: auto; margin-top: 0; padding: 6px 10px; font-size: 12px;">Clear</button>
    </div>

    <input
        id="username"
        type="email"
        autocomplete="username"
        placeholder="Email">

    <input
        id="password"
        type="password"
        autocomplete="current-password"
        placeholder="Password">

    <button
        class="primary"
        id="loginButton">
      Sign in to Hayder
    </button>

    <button
        type="button"
        class="secondary"
        id="googleSignInButton">
      Continue with Google
    </button>

    <div id="loginStatus"></div>
  </div>

  <!-- Active Assistant Card -->
  <div id="assistantCard" class="card hidden">

    <div id="sessionStatus" style="font-size: 13px; font-weight: 500; color: var(--text-tertiary); margin-bottom: 12px; display: flex; align-items: center; justify-content: space-between;">
      <span>Signed in</span>
      <span style="display: inline-flex; align-items: center; gap: 6px;">
        <span style="width: 8px; height: 8px; border-radius: 50%; background: #10b981;"></span>
        Operational
      </span>
    </div>

    <div id="billingUpgradeBanner" class="reconnect-banner hidden" style="background: #eff6ff; border-color: #bfdbfe; color: #1e3a8a; flex-direction: column; align-items: stretch; gap: 10px;">
      <div style="font-weight: 600;">Hayder Pro subscription is required to use assistant commands.</div>
      <div style="display: flex; gap: 8px; flex-wrap: wrap; align-items: center;">
        <button id="voiceCheckoutMonthlyBtn" type="button" class="primary" style="width: auto; margin-top: 0; padding: 8px 14px; font-size: 13px;">Choose Monthly &mdash; &pound;9.99/mo</button>
        <button id="voiceCheckoutAnnualBtn" type="button" class="secondary" style="width: auto; margin-top: 0; padding: 8px 14px; font-size: 13px;">Choose Annual &mdash; &pound;99/yr</button>
        <a id="voiceViewPricingLink" href="""" + pricing_href + r"""" class="btn btn-secondary btn-sm" style="margin-top: 0;">View Pricing</a>
      </div>
    </div>

    <textarea
        id="command"
        placeholder="Ask Hayder something... (e.g. 'What needs my attention?', 'What's on my calendar next?')"></textarea>

    <div style="display: flex; gap: 10px; flex-wrap: wrap;">
      <button
          id="micButton"
          class="voice"
          style="flex: 1 1 200px;">
        🎤 Speak to Hayder
      </button>

      <button
          id="sendButton"
          class="primary"
          style="flex: 1 1 140px;">
        Send command
      </button>
    </div>

    <button
        id="googleButton"
        class="secondary">
      🔗 Connect Google: Gmail read/send + Calendar read
    </button>

    <button
        id="manageBillingButton"
        type="button"
        class="secondary hidden">
      Manage Billing
    </button>

    <button
        id="logoutButton"
        class="danger">
      Sign out
    </button>

    <div id="status">Ready</div>

    <div id="heard"></div>

    <div id="reply"></div>

  </div>

</div>
</main>

""" + web.render_footer(base_path=normalized_base) + r"""

<script>

const COGNITO_DOMAIN = """ + cognito_domain_js + r""";
const COGNITO_CLIENT_ID = """ + cognito_client_id_js + r""";
const HAYDER_BASE_PATH = """ + base_path_js + r""";
const PKCE_VERIFIER_KEY = "hayder_pkce_verifier";
const OAUTH_STATE_KEY = "hayder_oauth_state";
const PENDING_CHECKOUT_PLAN_KEY = "hayder_pending_checkout_plan";

function hayderPath(path) {
    return HAYDER_BASE_PATH + path;
}

const loginCard =
    document.getElementById("loginCard");

const assistantCard =
    document.getElementById("assistantCard");

const loginButton =
    document.getElementById("loginButton");

const googleSignInButton =
    document.getElementById("googleSignInButton");

const googleButton =
    document.getElementById("googleButton");

const logoutButton =
    document.getElementById("logoutButton");

const micButton =
    document.getElementById("micButton");

const sendButton =
    document.getElementById("sendButton");

const usernameBox =
    document.getElementById("username");

const passwordBox =
    document.getElementById("password");

const commandBox =
    document.getElementById("command");

const loginStatus =
    document.getElementById("loginStatus");

const statusBox =
    document.getElementById("status");

const heardBox =
    document.getElementById("heard");

const replyBox =
    document.getElementById("reply");

const core =
    document.getElementById("core");

const reconnectBanner =
    document.getElementById("reconnectBanner");

const reconnectBannerBtn =
    document.getElementById("reconnectBannerBtn");

const checkoutNotice =
    document.getElementById("checkoutNotice");

const checkoutNoticeText =
    document.getElementById("checkoutNoticeText");

const cancelPendingCheckoutBtn =
    document.getElementById("cancelPendingCheckoutBtn");

const billingUpgradeBanner =
    document.getElementById("billingUpgradeBanner");

const voiceCheckoutMonthlyBtn =
    document.getElementById("voiceCheckoutMonthlyBtn");

const voiceCheckoutAnnualBtn =
    document.getElementById("voiceCheckoutAnnualBtn");

const manageBillingButton =
    document.getElementById("manageBillingButton");


function normalizeCheckoutPlan(value) {
    if (typeof value !== "string") return null;
    const cleaned = value.trim().toLowerCase();
    if (cleaned === "monthly" || cleaned === "annual") {
        return cleaned;
    }
    return null;
}


function isValidStripeCheckoutUrl(rawUrl) {
    if (typeof rawUrl !== "string") return false;
    const trimmed = rawUrl.trim();
    if (!trimmed || /[\s\\]/.test(trimmed)) return false;
    try {
        const parsed = new URL(trimmed);
        return (
            parsed.protocol === "https:"
            && parsed.hostname === "checkout.stripe.com"
            && !parsed.username
            && !parsed.password
            && (!parsed.port || parsed.port === "443")
            && parsed.pathname.length > 1
        );
    } catch (e) {
        return false;
    }
}


function isValidStripePortalUrl(rawUrl) {
    if (typeof rawUrl !== "string") return false;
    const trimmed = rawUrl.trim();
    if (!trimmed || /[\s\\]/.test(trimmed)) return false;
    try {
        const parsed = new URL(trimmed);
        return (
            parsed.protocol === "https:"
            && parsed.hostname === "billing.stripe.com"
            && !parsed.username
            && !parsed.password
            && (!parsed.port || parsed.port === "443")
            && parsed.pathname.length > 1
        );
    } catch (e) {
        return false;
    }
}


function resetBillingUI() {
    if (billingUpgradeBanner) {
        billingUpgradeBanner.classList.add("hidden");
    }
    if (manageBillingButton) {
        manageBillingButton.classList.add("hidden");
        manageBillingButton.disabled = false;
    }
}


function applyBillingStatus(data) {
    if (data && data.entitled === true) {
        if (billingUpgradeBanner) {
            billingUpgradeBanner.classList.add("hidden");
        }
        if (manageBillingButton) {
            if (data.manage_billing_available === true) {
                manageBillingButton.classList.remove("hidden");
            } else {
                manageBillingButton.classList.add("hidden");
            }
        }
        return;
    }

    if (manageBillingButton) {
        manageBillingButton.classList.add("hidden");
    }
    if (billingUpgradeBanner) {
        billingUpgradeBanner.classList.remove("hidden");
    }
}


function getPendingCheckoutPlan() {
    return normalizeCheckoutPlan(
        sessionStorage.getItem(PENDING_CHECKOUT_PLAN_KEY)
    );
}


function setPendingCheckoutPlan(plan) {
    const normalized = normalizeCheckoutPlan(plan);
    if (normalized) {
        sessionStorage.setItem(PENDING_CHECKOUT_PLAN_KEY, normalized);
    }
    updateCheckoutNotice();
}


function clearPendingCheckoutPlan() {
    sessionStorage.removeItem(PENDING_CHECKOUT_PLAN_KEY);
    updateCheckoutNotice();
}


function updateCheckoutNotice() {
    if (!checkoutNotice || !checkoutNoticeText) return;
    const plan = getPendingCheckoutPlan();
    if (!plan) {
        checkoutNotice.classList.add("hidden");
        checkoutNoticeText.textContent = "";
        return;
    }
    const label =
        plan === "annual"
            ? "Hayder Pro Annual (£99/year)"
            : "Hayder Pro Monthly (£9.99/month)";
    checkoutNoticeText.textContent =
        "Selected plan: " + label + ". Sign in to continue to secure checkout.";
    checkoutNotice.classList.remove("hidden");
}


function capturePendingCheckoutFromUrl() {
    const search = window.location.search || "";
    if (!search) {
        updateCheckoutNotice();
        return;
    }
    const params = new URLSearchParams(search);
    const plan = normalizeCheckoutPlan(params.get("checkout"));
    if (plan) {
        sessionStorage.setItem(PENDING_CHECKOUT_PLAN_KEY, plan);
        if (
            !params.get("code")
            && !params.get("error")
            && window.history
            && window.history.replaceState
        ) {
            window.history.replaceState({}, "", window.location.pathname || hayderPath("/voice"));
        }
    }
    updateCheckoutNotice();
}


async function startBillingCheckout(rawPlan) {
    const plan = normalizeCheckoutPlan(rawPlan);
    if (!plan) {
        return false;
    }

    if (statusBox) {
        statusBox.textContent = "Starting secure Stripe Checkout...";
    }

    try {
        let token = await getValidIdToken();

        let response = await fetch(
            hayderPath("/billing/checkout"),
            {
                method: "POST",
                headers: {
                    "Authorization": "Bearer " + token,
                    "Content-Type": "application/json"
                },
                body: JSON.stringify({
                    billingInterval: plan
                })
            }
        );

        if (response.status === 401) {
            const refreshed = await refreshSession();
            if (!refreshed) {
                setPendingCheckoutPlan(plan);
                showLogin();
                if (loginStatus) {
                    loginStatus.textContent = "Please sign in again to continue to checkout.";
                }
                return false;
            }
            token = await getValidIdToken();
            response = await fetch(
                hayderPath("/billing/checkout"),
                {
                    method: "POST",
                    headers: {
                        "Authorization": "Bearer " + token,
                        "Content-Type": "application/json"
                    },
                    body: JSON.stringify({
                        billingInterval: plan
                    })
                }
            );
        }

        if (response.status === 401) {
            clearSession();
            setPendingCheckoutPlan(plan);
            showLogin();
            if (loginStatus) {
                loginStatus.textContent = "Please sign in again to continue to checkout.";
            }
            return false;
        }

        const data = await response.json().catch(function() {
            return null;
        });

        if (response.status === 409) {
            clearPendingCheckoutPlan();
            if (billingUpgradeBanner) {
                billingUpgradeBanner.classList.add("hidden");
            }
            if (manageBillingButton) {
                manageBillingButton.classList.add("hidden");
            }
            if (statusBox) {
                statusBox.textContent =
                    (data && data.error)
                    || "This account already has complimentary Hayder Pro access.";
            }
            setVoiceVisualState("idle");
            return false;
        }

        if (response.status === 403) {
            if (billingUpgradeBanner) {
                billingUpgradeBanner.classList.remove("hidden");
            }
            if (statusBox) {
                statusBox.textContent =
                    (data && data.error)
                    || "Checkout is not available for this account.";
            }
            setVoiceVisualState("idle");
            return false;
        }

        if (!response.ok) {
            throw new Error(
                (data && data.error)
                || "Unable to create checkout session."
            );
        }

        if (!data || !isValidStripeCheckoutUrl(data.url)) {
            throw new Error("Invalid checkout URL returned.");
        }

        clearPendingCheckoutPlan();
        window.location.href = data.url;
        return true;
    } catch (error) {
        const msg = (error && error.message) || "Unable to create checkout session.";
        if (msg.toLowerCase().includes("sign in")) {
            clearSession();
            setPendingCheckoutPlan(plan);
            showLogin();
            if (loginStatus) {
                loginStatus.textContent = "Please sign in to continue to checkout.";
            }
            return false;
        }
        if (statusBox) {
            statusBox.textContent = "Checkout error: " + msg;
        }
        setVoiceVisualState("error");
        return false;
    }
}


async function refreshBillingStatusUI() {
    try {
        let token = await getValidIdToken();

        let response = await fetch(
            hayderPath("/billing/status"),
            {
                method: "GET",
                headers: {
                    "Authorization": "Bearer " + token
                }
            }
        );

        if (response.status === 401) {
            const refreshed = await refreshSession();
            if (!refreshed) {
                clearSession();
                showLogin();
                if (loginStatus) {
                    loginStatus.textContent = "Please sign in again to continue.";
                }
                return null;
            }
            token = await getValidIdToken();
            response = await fetch(
                hayderPath("/billing/status"),
                {
                    method: "GET",
                    headers: {
                        "Authorization": "Bearer " + token
                    }
                }
            );
            if (response.status === 401) {
                clearSession();
                showLogin();
                if (loginStatus) {
                    loginStatus.textContent = "Please sign in again to continue.";
                }
                return null;
            }
        }

        if (response.status === 403) {
            applyBillingStatus({ entitled: false, manage_billing_available: false });
            return null;
        }

        if (response.status === 409) {
            applyBillingStatus({ entitled: true, manage_billing_available: false });
            return null;
        }

        const data = await response.json().catch(function() {
            return null;
        });

        if (!response.ok || !data) {
            if (manageBillingButton) {
                manageBillingButton.classList.add("hidden");
            }
            return null;
        }

        applyBillingStatus(data);
        return data;
    } catch (error) {
        const msg = (error && error.message) || "";
        if (msg.toLowerCase().includes("sign in")) {
            clearSession();
            showLogin();
            if (loginStatus) {
                loginStatus.textContent = "Please sign in again to continue.";
            }
            return null;
        }
        if (manageBillingButton) {
            manageBillingButton.classList.add("hidden");
        }
        return null;
    }
}


async function openBillingPortal() {
    if (manageBillingButton) {
        manageBillingButton.disabled = true;
    }
    if (statusBox) {
        statusBox.textContent = "Opening Stripe Billing Portal...";
    }

    try {
        let token = await getValidIdToken();

        let response = await fetch(
            hayderPath("/billing/portal"),
            {
                method: "POST",
                headers: {
                    "Authorization": "Bearer " + token,
                    "Content-Type": "application/json"
                },
                body: JSON.stringify({})
            }
        );

        if (response.status === 401) {
            const refreshed = await refreshSession();
            if (!refreshed) {
                clearSession();
                showLogin();
                if (loginStatus) {
                    loginStatus.textContent = "Please sign in again to manage billing.";
                }
                return false;
            }
            token = await getValidIdToken();
            response = await fetch(
                hayderPath("/billing/portal"),
                {
                    method: "POST",
                    headers: {
                        "Authorization": "Bearer " + token,
                        "Content-Type": "application/json"
                    },
                    body: JSON.stringify({})
                }
            );
            if (response.status === 401) {
                clearSession();
                showLogin();
                if (loginStatus) {
                    loginStatus.textContent = "Please sign in again to manage billing.";
                }
                return false;
            }
        }

        const data = await response.json().catch(function() {
            return null;
        });

        if (response.status === 409) {
            if (manageBillingButton) {
                manageBillingButton.classList.add("hidden");
            }
            if (statusBox) {
                statusBox.textContent =
                    (data && data.error)
                    || "Complimentary Hayder Pro accounts do not use paid Stripe billing.";
            }
            setVoiceVisualState("idle");
            return false;
        }

        if (response.status === 403) {
            applyBillingStatus({ entitled: false, manage_billing_available: false });
            if (statusBox) {
                statusBox.textContent =
                    (data && data.error)
                    || "Hayder Pro subscription is required to manage billing.";
            }
            setVoiceVisualState("idle");
            return false;
        }

        if (!response.ok) {
            throw new Error(
                (data && data.error)
                || "Unable to open Stripe Billing Portal."
            );
        }

        if (!data || !isValidStripePortalUrl(data.url)) {
            throw new Error("Invalid billing portal URL returned.");
        }

        window.location.href = data.url;
        return true;
    } catch (error) {
        const msg = (error && error.message) || "Unable to open Stripe Billing Portal.";
        if (msg.toLowerCase().includes("sign in")) {
            clearSession();
            showLogin();
            if (loginStatus) {
                loginStatus.textContent = "Please sign in again to manage billing.";
            }
            return false;
        }
        if (statusBox) {
            statusBox.textContent = "Billing portal error: " + msg;
        }
        setVoiceVisualState("error");
        return false;
    } finally {
        if (manageBillingButton) {
            manageBillingButton.disabled = false;
        }
    }
}


async function maybeResumePendingCheckout() {
    const plan = getPendingCheckoutPlan();
    if (!plan) {
        return false;
    }
    return await startBillingCheckout(plan);
}


if (voiceCheckoutMonthlyBtn) {
    voiceCheckoutMonthlyBtn.addEventListener(
        "click",
        function() {
            startBillingCheckout("monthly");
        }
    );
}


if (voiceCheckoutAnnualBtn) {
    voiceCheckoutAnnualBtn.addEventListener(
        "click",
        function() {
            startBillingCheckout("annual");
        }
    );
}


if (manageBillingButton) {
    manageBillingButton.addEventListener(
        "click",
        function() {
            openBillingPortal();
        }
    );
}


if (cancelPendingCheckoutBtn) {
    cancelPendingCheckoutBtn.addEventListener(
        "click",
        function() {
            clearPendingCheckoutPlan();
        }
    );
}


function setVoiceVisualState(state) {
    if (!core) return;
    core.className = "core " + state;

    if (state === "reconnect") {
        if (reconnectBanner) reconnectBanner.classList.remove("hidden");
    } else {
        if (reconnectBanner && state !== "error") {
            // Keep banner visible if reconnect is needed unless explicitly dismissed
        }
    }

    if (micButton) {
        if (state === "listening") {
            micButton.classList.add("recording");
            micButton.textContent = "🛑 Listening... Click to Stop";
        } else {
            micButton.classList.remove("recording");
            micButton.textContent = "🎤 Speak to Hayder";
        }
    }
}


function saveSession(data) {

    sessionStorage.setItem(
        "hayder_id_token",
        data.id_token
    );

    if (data.refresh_token) {

        sessionStorage.setItem(
            "hayder_refresh_token",
            data.refresh_token
        );
    }

    const expiresAt =
        Date.now()
        + (
            (data.expires_in || 3600)
            * 1000
        );

    sessionStorage.setItem(
        "hayder_expires_at",
        String(expiresAt)
    );
}


function clearSession() {

    sessionStorage.removeItem(
        "hayder_id_token"
    );

    sessionStorage.removeItem(
        "hayder_refresh_token"
    );

    sessionStorage.removeItem(
        "hayder_expires_at"
    );

    clearPkceState();
}


function showAssistant() {

    loginCard.classList.add(
        "hidden"
    );

    assistantCard.classList.remove(
        "hidden"
    );

    passwordBox.value = "";

    statusBox.textContent =
        "Ready";

    setVoiceVisualState("idle");
}


function showLogin() {

    resetBillingUI();

    assistantCard.classList.add(
        "hidden"
    );

    loginCard.classList.remove(
        "hidden"
    );

    if (googleSignInButton) {
        googleSignInButton.disabled = false;
    }

    setVoiceVisualState("idle");
}


async function login() {

    const username =
        usernameBox.value.trim();

    const password =
        passwordBox.value;

    if (!username || !password) {

        loginStatus.textContent =
            "Enter your email and password.";

        return;
    }

    loginButton.disabled = true;

    loginStatus.textContent =
        "Signing in...";

    try {

        const response =
            await fetch(
                hayderPath("/auth/login"),
                {
                    method: "POST",
                    headers: {
                        "Content-Type":
                            "application/json"
                    },
                    body: JSON.stringify({
                        username: username,
                        password: password
                    })
                }
            );

        const data =
            await response.json();

        if (!response.ok) {

            loginStatus.textContent =
                data.error
                || "Login failed.";

            return;
        }

        saveSession(data);

        loginStatus.textContent = "";

        showAssistant();

        const resumedCheckout =
            await maybeResumePendingCheckout();
        if (!resumedCheckout) {
            await refreshBillingStatusUI();
        }

    } catch (error) {

        loginStatus.textContent =
            "Login error: "
            + error.message;

    } finally {

        loginButton.disabled =
            false;
    }
}


async function refreshSession() {

    const refreshToken =
        sessionStorage.getItem(
            "hayder_refresh_token"
        );

    if (!refreshToken) {
        return false;
    }

    try {

        const response =
            await fetch(
                hayderPath("/auth/refresh"),
                {
                    method: "POST",
                    headers: {
                        "Content-Type":
                            "application/json"
                    },
                    body: JSON.stringify({
                        refresh_token:
                            refreshToken
                    })
                }
            );

        const data =
            await response.json();

        if (!response.ok) {

            clearSession();

            showLogin();

            return false;
        }

        saveSession({
            id_token:
                data.id_token,

            refresh_token:
                refreshToken,

            expires_in:
                data.expires_in
        });

        return true;

    } catch (error) {

        return false;
    }
}


async function getValidIdToken() {

    let idToken =
        sessionStorage.getItem(
            "hayder_id_token"
        );

    const expiresAt =
        Number(
            sessionStorage.getItem(
                "hayder_expires_at"
            )
            || 0
        );

    const refreshEarly =
        5 * 60 * 1000;

    if (
        !idToken
        ||
        Date.now()
        >= (
            expiresAt
            - refreshEarly
        )
    ) {

        const refreshed =
            await refreshSession();

        if (!refreshed) {

            throw new Error(
                "Please sign in again."
            );
        }

        idToken =
            sessionStorage.getItem(
                "hayder_id_token"
            );
    }

    return idToken;
}


let cachedCalmVoice = null;

function loadVoices() {
    if (!("speechSynthesis" in window)) return null;
    const voices = window.speechSynthesis.getVoices();
    if (!voices || voices.length === 0) return null;

    // Filter out known legacy/robotic synthesizers (eSpeak, speech-dispatcher, mbrola, etc.)
    const isRobotic = (v) => {
        const n = (v.name || "").toLowerCase();
        return n.includes("espeak") || n.includes("speech-dispatcher") || n.includes("festival") || n.includes("mbrola");
    };

    // Priority 1: Top-tier natural/neural UK English voices (calm, warm, professional British cadence)
    const tier1Names = [
        "Microsoft Ryan Online (Natural) - English (United Kingdom)",
        "Microsoft Libby Online (Natural) - English (United Kingdom)",
        "Microsoft Sonia Online (Natural) - English (United Kingdom)",
        "Google UK English Male",
        "Google UK English Female",
        "Daniel (Enhanced)",
        "Oliver (Enhanced)",
        "Serena (Enhanced)",
        "Arthur",
        "Martha",
        "Daniel",
        "Serena"
    ];

    for (const name of tier1Names) {
        const match = voices.find(v => (v.name === name || v.name.includes(name)) && (v.lang === "en-GB" || v.lang.startsWith("en")));
        if (match) {
            cachedCalmVoice = match;
            return match;
        }
    }

    // Priority 2: Any neural/natural UK English voice
    const ukNeural = voices.find(v =>
        v.lang === "en-GB" &&
        !isRobotic(v) &&
        (v.name.includes("Natural") || v.name.includes("Neural") || v.name.includes("Online") || v.name.includes("Enhanced") || v.name.includes("Premium") || v.name.includes("Google"))
    );
    if (ukNeural) {
        cachedCalmVoice = ukNeural;
        return ukNeural;
    }

    // Priority 3: Any neural/natural English voice (e.g. US/IE/AU Natural or Neural)
    const anyNeural = voices.find(v =>
        v.lang.startsWith("en") &&
        !isRobotic(v) &&
        (v.name.includes("Natural") || v.name.includes("Neural") || v.name.includes("Online") || v.name.includes("Enhanced") || v.name.includes("Premium") || v.name.includes("Google"))
    );
    if (anyNeural) {
        cachedCalmVoice = anyNeural;
        return anyNeural;
    }

    // Priority 4: Clean standard en-GB voice (non-robotic)
    const enGb = voices.find(v => v.lang === "en-GB" && !isRobotic(v));
    if (enGb) {
        cachedCalmVoice = enGb;
        return enGb;
    }

    // Priority 5: Any clean English voice (non-robotic)
    const anyEn = voices.find(v => v.lang.startsWith("en") && !isRobotic(v));
    if (anyEn) {
        cachedCalmVoice = anyEn;
        return anyEn;
    }

    // Fallback: any en-GB, then any en, then first available
    const fallback = voices.find(v => v.lang === "en-GB") || voices.find(v => v.lang.startsWith("en")) || voices[0];
    cachedCalmVoice = fallback || null;
    return cachedCalmVoice;
}

if ("speechSynthesis" in window) {
    // Eagerly cache voices when browser synthesis catalog loads
    window.speechSynthesis.onvoiceschanged = function() {
        loadVoices();
    };
    loadVoices();
}

function getCalmVoice() {
    if (cachedCalmVoice) return cachedCalmVoice;
    return loadVoices();
}


function cleanSpokenText(text) {
    if (!text) return "";
    let s = text;

    // Remove HTML markup
    s = s.replace(/<[^>]*>/g, " ");

    // Remove markdown code blocks and inline code
    s = s.replace(/```[\s\S]*?```/g, " ");
    s = s.replace(/`([^`]+)`/g, "$1");

    // Remove markdown headers, bold, italics, strikethrough
    s = s.replace(/^#{1,6}\s+/gm, "");
    s = s.replace(/\*\*([^*]+)\*\*/g, "$1");
    s = s.replace(/\*([^*]+)\*/g, "$1");
    s = s.replace(/__([^_]+)__/g, "$1");
    s = s.replace(/_([^_]+)_/g, "$1");
    s = s.replace(/~~([^~]+)~~/g, "$1");

    // Remove bullet points / list markers at line starts
    s = s.replace(/^[\s]*[-*+]\s+/gm, "");
    s = s.replace(/^[\s]*\d+\.\s+/gm, "");

    // Expand common abbreviations so the speech engine doesn't break sentences awkwardly
    s = s.replace(/\be\.g\.,?\s*/gi, "for example, ");
    s = s.replace(/\bi\.e\.,?\s*/gi, "that is, ");
    s = s.replace(/\bvs\.\s*/gi, "versus ");
    s = s.replace(/\bapprox\.\s*/gi, "approximately ");
    s = s.replace(/\betc\.\s*/gi, "etcetera. ");
    s = s.replace(/\bdept\.\s*/gi, "department ");
    s = s.replace(/\bmin\b/gi, "minute");
    s = s.replace(/\bmins\b/gi, "minutes");
    s = s.replace(/\bhr\b/gi, "hour");
    s = s.replace(/\bhrs\b/gi, "hours");
    s = s.replace(/\/month\b/gi, " per month");

    // Expand time formatting
    s = s.replace(/(\d{1,2}):00\s*(am|pm|a\.m\.|p\.m\.)/gi, "$1 $2");
    s = s.replace(/\ba\.m\.\b/gi, "A M");
    s = s.replace(/\bp\.m\.\b/gi, "P M");

    // Expand currency formatting
    s = s.replace(/£(\d+)\.(\d{2})\b/g, "$1 pounds $2 pence");
    s = s.replace(/£(\d+)\b/g, "$1 pounds");
    s = s.replace(/\$(\d+)\.(\d{2})\b/g, "$1 dollars $2 cents");
    s = s.replace(/\$(\d+)\b/g, "$1 dollars");

    // Clean emails: name@domain.com -> name at domain dot com
    s = s.replace(/([a-zA-Z0-9_.+-]+)@([a-zA-Z0-9-]+)\.([a-zA-Z0-9-.]+)/g, "$1 at $2 dot $3");

    // Convert em-dashes, en-dashes, and ellipses to natural pauses
    s = s.replace(/[—–]/g, ", ");
    s = s.replace(/\.{3,}/g, ", ");

    // Clean up whitespace and punctuation
    s = s.replace(/\s+,/g, ",");
    s = s.replace(/\s+/g, " ").trim();

    return s;
}


function speak(text) {

    if (!("speechSynthesis" in window)) {
        return;
    }

    window.speechSynthesis.cancel();

    const cleanText = cleanSpokenText(text);
    if (!cleanText) return;

    // For concise or moderate replies (< 320 chars), speak as a single utterance
    // to preserve natural human prosody, breath, and intonation without awkward chunk pauses.
    let chunks = [];
    if (cleanText.length <= 320) {
        chunks = [cleanText];
    } else {
        // Split at sentence boundaries (full stop, exclamation, question mark)
        const rawSentences = cleanText.match(/[^.!?]+[.!?]+|[^.!?]+$/g) || [cleanText];
        let current = "";
        for (const sentence of rawSentences) {
            const trimmed = sentence.trim();
            if (!trimmed) continue;
            if ((current + " " + trimmed).length > 280) {
                if (current.trim()) chunks.push(current.trim());
                current = trimmed;
            } else {
                current = current ? (current + " " + trimmed) : trimmed;
            }
        }
        if (current.trim()) chunks.push(current.trim());
    }

    if (chunks.length === 0) return;

    const calmVoice = getCalmVoice();

    // Chrome keepalive timer to prevent speech engine stall on longer passages
    let keepAliveTimer = null;
    function startKeepAlive() {
        stopKeepAlive();
        keepAliveTimer = setInterval(function() {
            if (window.speechSynthesis.speaking) {
                window.speechSynthesis.pause();
                window.speechSynthesis.resume();
            }
        }, 10000);
    }
    function stopKeepAlive() {
        if (keepAliveTimer) {
            clearInterval(keepAliveTimer);
            keepAliveTimer = null;
        }
    }

    function speakChunk(index) {
        if (index >= chunks.length) {
            stopKeepAlive();
            const replyText = (replyBox ? replyBox.textContent : "").toLowerCase();
            if (replyText.includes("reconnect") || replyText.includes("not connected")) {
                setVoiceVisualState("reconnect");
            } else {
                setVoiceVisualState("idle");
            }
            if (statusBox && statusBox.textContent === "Hayder is speaking...") {
                statusBox.textContent = "Ready";
            }
            return;
        }

        const utterance =
            new SpeechSynthesisUtterance(
                chunks[index]
            );

        if (calmVoice) {
            utterance.voice = calmVoice;
        }
        // Warm, calm, measured pacing and pitch
        utterance.rate = 0.95;
        utterance.pitch = 0.98;
        utterance.volume = 1.0;

        utterance.onstart =
            function () {
                startKeepAlive();
                setVoiceVisualState("speaking");
                if (statusBox) statusBox.textContent = "Hayder is speaking...";
            };

        utterance.onend =
            function () {
                speakChunk(
                    index + 1
                );
            };

        utterance.onerror =
            function () {
                // Continue rather than losing the
                // rest of Hayder's reply.
                speakChunk(
                    index + 1
                );
            };

        window.speechSynthesis.speak(
            utterance
        );
    }

    speakChunk(0);
}


async function sendToHayder(message) {

    core.className =
        "core thinking";

    statusBox.textContent =
        "Hayder is working...";

    try {

        const chatUrl =
            typeof hayderPath === "function"
                ? hayderPath("/chat")
                : "/chat";

        let token =
            await getValidIdToken();

        let response =
            await fetch(
                chatUrl,
                {
                    method: "POST",
                    headers: {
                        "Authorization":
                            "Bearer "
                            + token,

                        "Content-Type":
                            "application/json"
                    },

                    body: JSON.stringify({
                        message: message
                    })
                }
            );


        if (response.status === 401) {

            const refreshed =
                await refreshSession();

            if (!refreshed) {

                throw new Error(
                    "Session expired. "
                    + "Please sign in again."
                );
            }

            token =
                await getValidIdToken();

            response =
                await fetch(
                    chatUrl,
                    {
                        method: "POST",

                        headers: {
                            "Authorization":
                                "Bearer "
                                + token,

                            "Content-Type":
                                "application/json"
                        },

                        body: JSON.stringify({
                            message: message
                        })
                    }
                );
        }


        const data =
            await response.json();


        if (!response.ok) {

            if (
                response.status === 403
                && data
                && data.error === "SUBSCRIPTION_REQUIRED"
            ) {
                if (billingUpgradeBanner) {
                    billingUpgradeBanner.classList.remove("hidden");
                }
                throw new Error(
                    "Hayder Pro subscription required. Visit Pricing to subscribe."
                );
            }

            const hasReply =
                Boolean(
                    data
                    && typeof data.reply === "string"
                    && data.reply.trim()
                );

            if (!hasReply) {

                throw new Error(
                    (data && data.error)
                    || "Hayder request failed."
                );
            }
        }


        const reply =
            data.reply
            || "Hayder completed the request.";


        replyBox.textContent =
            "Hayder:\n"
            + reply;


        statusBox.textContent =
            data.tool
            ? "Tool: " + data.tool
            : "Hayder replied";


        speak(reply);

    } catch (error) {

        statusBox.textContent =
            error.message;

        if (
            error.message.includes(
                "sign in"
            )
        ) {

            clearSession();

            showLogin();
        }

    } finally {

        core.className =
            "core";
    }
}


loginButton.addEventListener(
    "click",
    login
);


passwordBox.addEventListener(
    "keydown",
    function(event) {

        if (
            event.key
            === "Enter"
        ) {

            login();
        }
    }
);


async function triggerGoogleConnect() {
    statusBox.textContent =
        "Preparing Google connection...";

    try {

        const token =
            await getValidIdToken();

        const response =
            await fetch(
                hayderPath("/oauth/google/connect"),
                {
                    method: "GET",
                    headers: {
                        "Authorization":
                            "Bearer " + token
                    }
                }
            );

        const data =
            await response.json();

        if (!response.ok) {
            throw new Error(
                data.error
                || data.message
                || "Google connection failed."
            );
        }

        if (!data.authorization_url) {
            throw new Error(
                "Google authorization URL was not returned."
            );
        }

        window.location.href =
            data.authorization_url;

    } catch (error) {

        statusBox.textContent =
            error.message;

        setVoiceVisualState("error");
    }
}

googleButton.addEventListener(
    "click",
    triggerGoogleConnect
);

if (reconnectBannerBtn) {
    reconnectBannerBtn.addEventListener(
        "click",
        triggerGoogleConnect
    );
}


logoutButton.addEventListener(
    "click",
    function() {

        window.speechSynthesis.cancel();

        clearSession();
        clearPendingCheckoutPlan();

        showLogin();
    }
);


function checkAndUpdateVisualState() {
    const replyText = (replyBox ? replyBox.textContent : "").toLowerCase();
    const statusText = (statusBox ? statusBox.textContent : "").toLowerCase();
    if (replyText.includes("reconnect") || replyText.includes("not connected")) {
        setVoiceVisualState("reconnect");
    } else if (statusText.includes("error") || statusText.includes("failed") || statusText.includes("timeout")) {
        setVoiceVisualState("error");
    }
}

sendButton.addEventListener(
    "click",
    async function() {

        const message =
            commandBox.value.trim();

        if (!message) {

            statusBox.textContent =
                "Enter a command first.";

            return;
        }

        heardBox.textContent =
            "You:\n"
            + message;

        await sendToHayder(
            message
        );
        checkAndUpdateVisualState();
    }
);


let activeRecognition = null;

micButton.addEventListener(
    "click",
    function() {

        if (activeRecognition) {
            activeRecognition.stop();
            activeRecognition = null;
            setVoiceVisualState("idle");
            statusBox.textContent = "Ready";
            return;
        }

        const SpeechRecognition =
            window.SpeechRecognition
            ||
            window.webkitSpeechRecognition;


        if (!SpeechRecognition) {

            statusBox.textContent =
                "Voice recognition "
                + "is not supported "
                + "by this browser.";

            return;
        }


        const recognition =
            new SpeechRecognition();

        activeRecognition = recognition;

        recognition.lang =
            "en-GB";

        recognition.interimResults =
            false;

        recognition.maxAlternatives =
            1;


        core.className =
            "core listening";

        setVoiceVisualState("listening");

        statusBox.textContent =
            "Listening...";


        recognition.start();


        recognition.onresult =
            async function(event) {

                const message =
                    event.results[0][0]
                    .transcript;


                commandBox.value =
                    message;


                heardBox.textContent =
                    "You:\n"
                    + message;


                activeRecognition = null;

                await sendToHayder(
                    message
                );
                checkAndUpdateVisualState();
            };


        recognition.onerror =
            function(event) {

                core.className =
                    "core";

                activeRecognition = null;

                setVoiceVisualState("error");

                let errMsg = "Microphone unavailable.";
                if (event.error === "not-allowed" || event.error === "service-not-allowed") {
                    errMsg = "Microphone access was declined. Please allow microphone permissions in your browser.";
                } else if (event.error === "no-speech") {
                    errMsg = "No speech detected. Click Speak to try again.";
                } else if (event.error === "network") {
                    errMsg = "Network error during speech recognition.";
                } else if (event.error) {
                    errMsg = "Microphone error: " + event.error;
                }

                statusBox.textContent =
                    errMsg;
            };


        recognition.onend =
            function() {

                activeRecognition = null;

                if (
                    statusBox.textContent
                    === "Listening..."
                ) {

                    core.className =
                        "core";

                    setVoiceVisualState("idle");

                    statusBox.textContent =
                        "Ready";
                }
            };
    }
);


async function restoreSession() {

    capturePendingCheckoutFromUrl();

    const handledCallback =
        await handleGoogleSignInCallback();

    if (handledCallback) {
        return;
    }

    const existingIdToken =
        sessionStorage.getItem(
            "hayder_id_token"
        );

    const existingExpiresAt =
        Number(
            sessionStorage.getItem(
                "hayder_expires_at"
            )
            || 0
        );

    if (
        existingIdToken
        && Date.now() < (existingExpiresAt - 60 * 1000)
    ) {
        showAssistant();
        const resumedCheckout = await maybeResumePendingCheckout();
        if (!resumedCheckout) {
            await refreshBillingStatusUI();
        }
        return;
    }

    const refreshToken =
        sessionStorage.getItem(
            "hayder_refresh_token"
        );

    if (!refreshToken) {

        showLogin();

        return;
    }

    const ok =
        await refreshSession();

    if (ok) {

        showAssistant();
        const resumedCheckout = await maybeResumePendingCheckout();
        if (!resumedCheckout) {
            await refreshBillingStatusUI();
        }

    } else {

        showLogin();
    }
}


function stripTrailingSlashes(url) {
    let result = String(url || "");
    while (result.endsWith("/")) {
        result = result.slice(0, -1);
    }
    return result;
}


function base64UrlEncode(bytes) {
    let binary = "";
    for (let i = 0; i < bytes.length; i++) {
        binary += String.fromCharCode(bytes[i]);
    }
    return btoa(binary)
        .split("+").join("-")
        .split("/").join("_")
        .replace(/=+$/, "");
}


function generateRandomUrlSafeString(byteLength) {
    const bytes = new Uint8Array(byteLength || 32);
    window.crypto.getRandomValues(bytes);
    return base64UrlEncode(bytes);
}


async function computePkceChallenge(verifier) {
    const encoder = new TextEncoder();
    const data = encoder.encode(verifier);
    const digest = await window.crypto.subtle.digest("SHA-256", data);
    return base64UrlEncode(new Uint8Array(digest));
}


function clearPkceState() {
    sessionStorage.removeItem(PKCE_VERIFIER_KEY);
    sessionStorage.removeItem(OAUTH_STATE_KEY);
}


function getVoiceRedirectUri() {
    const basePath = HAYDER_BASE_PATH || (
        window.location
        && typeof window.location.pathname === "string"
        && (
            window.location.pathname === "/hayder/voice"
            || window.location.pathname.startsWith("/hayder/")
        )
            ? "/hayder"
            : ""
    );
    return window.location.origin + basePath + "/voice";
}


async function startGoogleSignIn() {
    if (
        !COGNITO_DOMAIN
        || COGNITO_DOMAIN.includes("placeholder")
        || !COGNITO_CLIENT_ID
        || COGNITO_CLIENT_ID.includes("PLACEHOLDER")
    ) {
        loginStatus.textContent =
            "Google sign-in is not configured yet.";
        return;
    }

    if (!window.crypto || !window.crypto.subtle) {
        loginStatus.textContent =
            "Secure Web Crypto API is required for Google sign-in.";
        return;
    }

    if (googleSignInButton) {
        googleSignInButton.disabled = true;
    }
    loginStatus.textContent = "Redirecting to Google sign-in...";

    try {
        const verifier = generateRandomUrlSafeString(32);
        const state = generateRandomUrlSafeString(24);
        const challenge = await computePkceChallenge(verifier);

        sessionStorage.setItem(PKCE_VERIFIER_KEY, verifier);
        sessionStorage.setItem(OAUTH_STATE_KEY, state);

        const params = new URLSearchParams({
            identity_provider: "Google",
            response_type: "code",
            client_id: COGNITO_CLIENT_ID,
            redirect_uri: getVoiceRedirectUri(),
            scope: "openid email profile",
            state: state,
            code_challenge: challenge,
            code_challenge_method: "S256"
        });

        window.location.href =
            stripTrailingSlashes(COGNITO_DOMAIN)
            + "/oauth2/authorize?"
            + params.toString();
    } catch (error) {
        clearPkceState();
        if (googleSignInButton) {
            googleSignInButton.disabled = false;
        }
        loginStatus.textContent =
            "Google sign-in error: " + error.message;
    }
}


async function handleGoogleSignInCallback() {
    const search = window.location.search || "";
    if (!search) {
        return false;
    }

    const params = new URLSearchParams(search);
    const code = params.get("code");
    const returnedState = params.get("state");
    const oauthError = params.get("error");
    const oauthErrorDesc = params.get("error_description");

    if (!code && !oauthError) {
        return false;
    }

    if (window.history && window.history.replaceState) {
        window.history.replaceState({}, "", window.location.pathname || hayderPath("/voice"));
    }

    const expectedState = sessionStorage.getItem(OAUTH_STATE_KEY);
    const verifier = sessionStorage.getItem(PKCE_VERIFIER_KEY);
    clearPkceState();

    if (oauthError) {
        showLogin();
        loginStatus.textContent =
            "Google sign-in failed: " + (oauthErrorDesc || oauthError);
        return true;
    }

    if (!expectedState || !returnedState || returnedState !== expectedState) {
        showLogin();
        loginStatus.textContent =
            "Google sign-in failed: invalid OAuth state.";
        return true;
    }

    if (!verifier) {
        showLogin();
        loginStatus.textContent =
            "Google sign-in failed: missing PKCE verifier.";
        return true;
    }

    loginStatus.textContent = "Completing Google sign-in...";

    try {
        const body = new URLSearchParams({
            grant_type: "authorization_code",
            client_id: COGNITO_CLIENT_ID,
            code: code,
            redirect_uri: getVoiceRedirectUri(),
            code_verifier: verifier
        });

        const response = await fetch(
            stripTrailingSlashes(COGNITO_DOMAIN) + "/oauth2/token",
            {
                method: "POST",
                headers: {
                    "Content-Type": "application/x-www-form-urlencoded"
                },
                body: body.toString()
            }
        );

        const data = await response.json().catch(function() {
            return null;
        });

        if (!response.ok || !data || !data.id_token) {
            throw new Error(
                (data && (data.error_description || data.error))
                || "Token exchange failed."
            );
        }

        saveSession({
            id_token: data.id_token,
            refresh_token: data.refresh_token,
            expires_in: data.expires_in || 3600
        });

        loginStatus.textContent = "";
        showAssistant();
        let resumedCheckout = false;
        if (typeof maybeResumePendingCheckout === "function") {
            resumedCheckout = await maybeResumePendingCheckout();
        }
        if (!resumedCheckout && typeof refreshBillingStatusUI === "function") {
            await refreshBillingStatusUI();
        }
        return true;
    } catch (error) {
        clearSession();
        showLogin();
        loginStatus.textContent =
            "Google sign-in error: " + error.message;
        return true;
    }
}


if (googleSignInButton) {
    googleSignInButton.addEventListener(
        "click",
        startGoogleSignIn
    );
}


restoreSession();

</script>

</body>
</html>
"""

    return {
        "statusCode": 200,
        "headers": {
            "content-type": "text/html; charset=utf-8",
            "cache-control": "no-store",
        },
        "body": html,
    }


def lambda_handler(event, context):
    """
    Main entrypoint for public web pages and voice assistant.
    Dispatches by rawPath (both direct and API Gateway base-path-stripped):
      /voice, /hayder/voice -> render_voice_page()
      "", /, /hayder, /hayder/, /features, /hayder/features, etc. -> web.render_page()
    """
    base_path = web.resolve_base_path(event)
    path = ""
    method = ""
    has_http_request = False
    if isinstance(event, dict):
        request_ctx = event.get("requestContext") or {}
        http_ctx = request_ctx.get("http") if isinstance(request_ctx, dict) else None
        if isinstance(http_ctx, dict):
            method = str(http_ctx.get("method") or "").strip().upper()
            has_http_request = True
        elif event.get("httpMethod"):
            method = str(event.get("httpMethod") or "").strip().upper()
            has_http_request = True

        if "rawPath" in event or "path" in event or event.get("routeKey") == "$default":
            has_http_request = True

        path = (
            event.get("rawPath")
            or (http_ctx.get("path") if isinstance(http_ctx, dict) else None)
            or event.get("path")
            or ""
        )

    # $default catches unmatched HTTP methods; reject non-GET requests safely
    if method and method != "GET":
        return {
            "statusCode": 404,
            "headers": {"content-type": "application/json"},
            "body": json.dumps({"message": "Not Found"}),
        }

    # Clean query strings if present
    if "?" in path:
        path = path.split("?", 1)[0]

    # Under API Gateway HTTP API custom-domain mapping (ApiMappingKey="hayder"),
    # exact GET /hayder strips to empty path "" and routes to $default.
    if not path and has_http_request:
        return web.render_page("/", base_path=base_path)

    # If path is specified and not the dedicated voice page, dispatch to web module
    if path and path not in ("/voice", "/voice/", "/hayder/voice", "/hayder/voice/"):
        return web.render_page(path, base_path=base_path)

    # Default (or /voice) returns the dedicated voice assistant page
    return render_voice_page(base_path=base_path)
