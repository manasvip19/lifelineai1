/* ==========================================
   LIFELINE AI MAIN APP
========================================== */

document.addEventListener(
    "DOMContentLoaded",
    () => {

        initLocation();

        initCounters();

        initScrollReveal();

        initParticles();

        initLiveClock();

    }
);

/* ==========================================
   USER LOCATION
========================================== */

function initLocation() {

    if (!navigator.geolocation) {

        console.log(
            "Geolocation not supported"
        );

        return;
    }

    navigator.geolocation.getCurrentPosition(

        (position) => {

            const lat =
                position.coords.latitude;

            const lon =
                position.coords.longitude;

            const latInput =
                document.getElementById(
                    "latitude"
                );

            const lonInput =
                document.getElementById(
                    "longitude"
                );

            if (latInput)
                latInput.value = lat;

            if (lonInput)
                lonInput.value = lon;

            console.log(
                "Location detected:",
                lat,
                lon
            );
        },

        (error) => {

            console.log(
                "Location access denied",
                error
            );

        }

    );

}

/* ==========================================
   ANIMATED COUNTERS
========================================== */

function animateCounter(
    element,
    target,
    duration = 1500
) {

    let start = 0;

    const increment =
        target /
        (duration / 16);

    const timer =
        setInterval(() => {

            start += increment;

            if (start >= target) {

                element.textContent =
                    target.toLocaleString();

                clearInterval(timer);

            } else {

                element.textContent =
                    Math.floor(start)
                    .toLocaleString();

            }

        }, 16);

}

function initCounters() {

    const cards =
        document.querySelectorAll(
            ".stat-card h2"
        );

    cards.forEach((card) => {

        const text =
            card.textContent;

        const value =
            parseInt(
                text.replace(/\D/g, "")
            );

        if (!isNaN(value)) {

            card.textContent = "0";

            animateCounter(
                card,
                value
            );

        }

    });

}

/* ==========================================
   SCROLL REVEAL
========================================== */

function initScrollReveal() {

    const observer =
        new IntersectionObserver(

            (entries) => {

                entries.forEach(
                    (entry) => {

                        if (
                            entry.isIntersecting
                        ) {

                            entry.target.style.opacity =
                                "1";

                            entry.target.style.transform =
                                "translateY(0)";

                        }

                    }
                );

            },

            {
                threshold: 0.1
            }

        );

    document
        .querySelectorAll(
            ".feature-panel,.stat-card,.dashboard-card,.glass"
        )
        .forEach((el) => {

            el.style.opacity = "0";

            el.style.transform =
                "translateY(40px)";

            el.style.transition =
                "all .7s ease";

            observer.observe(el);

        });

}

/* ==========================================
   LIVE CLOCK
========================================== */

function initLiveClock() {

    const clock =
        document.getElementById(
            "liveClock"
        );

    if (!clock) return;

    setInterval(() => {

        const now =
            new Date();

        clock.innerHTML =
            now.toLocaleString();

    }, 1000);

}

/* ==========================================
   PARTICLES
========================================== */

function initParticles() {

    if (
        typeof particlesJS ===
        "undefined"
    ) {
        return;
    }

    particlesJS(
        "particles-js",
        {

            particles: {

                number: {
                    value: 80
                },

                size: {
                    value: 3
                },

                move: {
                    speed: 2
                },

                opacity: {
                    value: 0.5
                },

                line_linked: {
                    enable: true
                }

            }

        }
    );

}

/* ==========================================
   AI COPILOT
========================================== */

async function askCopilot() {

    const input =
        document.getElementById(
            "userMessage"
        );

    const output =
        document.getElementById(
            "aiResponse"
        );

    if (
        !input ||
        !output
    ) return;

    const message =
        input.value.trim();

    if (!message) {

        output.innerHTML =
            `
            <div class="alert alert-warning">
            Please enter a question.
            </div>
            `;

        return;

    }

    output.innerHTML =
        `
        <div class="alert alert-info">
        Thinking...
        </div>
        `;

    try {

        const response =
            await fetch(
                "/api/copilot",
                {

                    method: "POST",

                    headers: {
                        "Content-Type":
                            "application/json"
                    },

                    body: JSON.stringify({
                        message: message
                    })

                }
            );

        const data =
            await response.json();

        output.innerHTML =
            `
            <div class="alert alert-dark">
            ${data.response}
            </div>
            `;

    } catch (error) {

        output.innerHTML =
            `
            <div class="alert alert-danger">
            AI service unavailable.
            </div>
            `;

    }

}

/* ==========================================
   COMMAND CENTER NOTIFICATIONS
========================================== */

function showNotification(
    title,
    message
) {

    const notification =
        document.createElement(
            "div"
        );

    notification.className =
        "lifeline-toast";

    notification.innerHTML =
        `
        <strong>${title}</strong>
        <br>
        ${message}
        `;

    notification.style.position =
        "fixed";

    notification.style.top =
        "20px";

    notification.style.right =
        "20px";

    notification.style.zIndex =
        "99999";

    notification.style.padding =
        "15px 20px";

    notification.style.borderRadius =
        "14px";

    notification.style.background =
        "#111827";

    notification.style.border =
        "1px solid rgba(255,255,255,.1)";

    document.body.appendChild(
        notification
    );

    setTimeout(() => {

        notification.remove();

    }, 4000);

}

/* ==========================================
   DEMO ALERTS
========================================== */

setTimeout(() => {

    showNotification(
        "LifeLine AI",
        "Emergency network online"
    );

}, 2000);