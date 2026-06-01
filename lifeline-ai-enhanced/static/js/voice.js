/* ==========================================
   LIFELINE AI VOICE ASSISTANT
========================================== */

let recognition = null;

/* ==========================================
   START VOICE SOS
========================================== */

function startVoice() {

    if (
        !(
            "webkitSpeechRecognition"
            in window
        )
    ) {

        alert(
            "Speech Recognition not supported in this browser."
        );

        return;
    }

    recognition =
        new webkitSpeechRecognition();

    recognition.continuous = false;

    recognition.interimResults = false;

    recognition.lang = "en-US";

    showVoiceStatus(
        "🎤 Listening..."
    );

    recognition.start();

    recognition.onresult =
        function (event) {

            const transcript =
                event.results[0][0]
                    .transcript
                    .toLowerCase();

            processVoiceCommand(
                transcript
            );

        };

    recognition.onerror =
        function () {

            showVoiceStatus(
                "❌ Voice Error"
            );

        };

    recognition.onend =
        function () {

            setTimeout(() => {

                removeVoiceStatus();

            }, 2000);

        };

}

/* ==========================================
   PROCESS COMMAND
========================================== */

function processVoiceCommand(
    text
) {

    showVoiceStatus(
        "✅ Detected: " + text
    );

    const emergencySelect =
        document.querySelector(
            'select[name="emergency"]'
        );

    if (!emergencySelect)
        return;

    /* HEART */

    if (
        text.includes("heart") ||
        text.includes("chest pain") ||
        text.includes("heart attack")
    ) {

        emergencySelect.value =
            "Heart Attack";

        showAlert(
            "Heart Attack Detected"
        );

        return;
    }

    /* STROKE */

    if (
        text.includes("stroke") ||
        text.includes("paralysis")
    ) {

        emergencySelect.value =
            "Stroke";

        showAlert(
            "Stroke Detected"
        );

        return;
    }

    /* ACCIDENT */

    if (
        text.includes("accident") ||
        text.includes("crash") ||
        text.includes("collision")
    ) {

        emergencySelect.value =
            "Accident";

        showAlert(
            "Accident Detected"
        );

        return;
    }

    /* BURN */

    if (
        text.includes("burn") ||
        text.includes("fire")
    ) {

        emergencySelect.value =
            "Burn Injury";

        showAlert(
            "Burn Emergency"
        );

        return;
    }

    /* POISON */

    if (
        text.includes("poison") ||
        text.includes("poisoning")
    ) {

        emergencySelect.value =
            "Poisoning";

        showAlert(
            "Poisoning Emergency"
        );

        return;
    }

    emergencySelect.value =
        "General Emergency";

}

/* ==========================================
   STATUS POPUP
========================================== */

function showVoiceStatus(
    text
) {

    let status =
        document.getElementById(
            "voice-status"
        );

    if (!status) {

        status =
            document.createElement(
                "div"
            );

        status.id =
            "voice-status";

        status.style.position =
            "fixed";

        status.style.bottom =
            "20px";

        status.style.right =
            "20px";

        status.style.padding =
            "15px 20px";

        status.style.background =
            "#111827";

        status.style.color =
            "#fff";

        status.style.borderRadius =
            "14px";

        status.style.zIndex =
            "999999";

        status.style.border =
            "1px solid rgba(255,255,255,.1)";

        document.body.appendChild(
            status
        );

    }

    status.innerHTML = text;

}

function removeVoiceStatus() {

    const status =
        document.getElementById(
            "voice-status"
        );

    if (status) {

        status.remove();

    }

}

/* ==========================================
   ALERT
========================================== */

function showAlert(
    message
) {

    const box =
        document.createElement(
            "div"
        );

    box.innerHTML =
        "🚨 " + message;

    box.style.position =
        "fixed";

    box.style.top =
        "20px";

    box.style.right =
        "20px";

    box.style.padding =
        "16px 24px";

    box.style.borderRadius =
        "12px";

    box.style.background =
        "#ef4444";

    box.style.color =
        "#fff";

    box.style.fontWeight =
        "bold";

    box.style.zIndex =
        "999999";

    document.body.appendChild(
        box
    );

    setTimeout(() => {

        box.remove();

    }, 4000);

}

console.log(
    "LifeLine AI Voice Assistant Loaded"
);