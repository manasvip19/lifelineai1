/* ==========================================
   LIFELINE AI COMMAND CENTER
========================================== */

document.addEventListener(
    "DOMContentLoaded",
    () => {

        loadLiveStats();

        loadChartData();

        startAutoRefresh();

        rotateInsights();

        startCommandCenterClock();

    }
);

/* ==========================================
   LIVE STATS
========================================== */

async function loadLiveStats() {

    try {

        const response =
            await fetch(
                "/api/live-stats"
            );

        const data =
            await response.json();

        updateMetric(
            "casesCount",
            data.total_cases
        );

        updateMetric(
            "efficiencyCount",
            data.response_efficiency + "%"
        );

        updateMetric(
            "ambulanceCount",
            data.active_ambulances
        );

    } catch (error) {

        console.error(
            "Live stats failed",
            error
        );

    }

}

/* ==========================================
   UPDATE METRIC
========================================== */

function updateMetric(
    id,
    value
) {

    const element =
        document.getElementById(id);

    if (!element) return;

    element.style.transform =
        "scale(1.08)";

    element.innerText = value;

    setTimeout(() => {

        element.style.transform =
            "scale(1)";

    }, 300);

}

/* ==========================================
   CHART DATA
========================================== */

let emergencyChart = null;

async function loadChartData() {

    try {

        const response =
            await fetch(
                "/api/chart-data"
            );

        const data =
            await response.json();

        createEmergencyChart(
            data.labels,
            data.values
        );

    } catch (error) {

        console.error(
            "Chart error",
            error
        );

    }

}

/* ==========================================
   CHART
========================================== */

function createEmergencyChart(
    labels,
    values
) {

    const canvas =
        document.getElementById(
            "trendChart"
        );

    if (!canvas) return;

    if (emergencyChart) {

        emergencyChart.destroy();

    }

    emergencyChart =
        new Chart(canvas, {

            type: "line",

            data: {

                labels: labels,

                datasets: [{

                    label:
                        "Emergency Cases",

                    data: values,

                    tension: 0.4,

                    fill: true

                }]

            },

            options: {

                responsive: true,

                maintainAspectRatio:
                    false

            }

        });

}

/* ==========================================
   INSIGHTS ROTATION
========================================== */

const insights = [

    "🔥 Accident incidents increased by 12% this week.",

    "🏥 Critical care bed availability at 84%.",

    "🚑 Average ambulance response time is 7.2 minutes.",

    "🌦 Heavy rainfall expected in 4 districts.",

    "🤖 AI predicts increased emergency demand tonight."

];

function rotateInsights() {

    const cards =
        document.querySelectorAll(
            ".insight-card"
        );

    if (!cards.length) return;

    let index = 0;

    setInterval(() => {

        cards.forEach(
            (card, i) => {

                card.innerHTML =
                    insights[
                        (index + i)
                        %
                        insights.length
                    ];

            }
        );

        index++;

    }, 5000);

}

/* ==========================================
   AUTO REFRESH
========================================== */

function startAutoRefresh() {

    setInterval(() => {

        loadLiveStats();

    }, 5000);

}

/* ==========================================
   COMMAND CLOCK
========================================== */

function startCommandCenterClock() {

    const clock =
        document.getElementById(
            "commandClock"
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
   EMERGENCY ALERT EFFECT
========================================== */

function triggerEmergencyAlert() {

    const alertBar =
        document.createElement(
            "div"
        );

    alertBar.innerHTML =
        "🚨 HIGH PRIORITY INCIDENT DETECTED";

    alertBar.style.position =
        "fixed";

    alertBar.style.top =
        "0";

    alertBar.style.left =
        "0";

    alertBar.style.width =
        "100%";

    alertBar.style.padding =
        "12px";

    alertBar.style.textAlign =
        "center";

    alertBar.style.zIndex =
        "999999";

    alertBar.style.fontWeight =
        "bold";

    alertBar.style.background =
        "#ef4444";

    document.body.appendChild(
        alertBar
    );

    setTimeout(() => {

        alertBar.remove();

    }, 5000);

}

/* ==========================================
   LIVE FEED ANIMATION
========================================== */

function animateTableRows() {

    const rows =
        document.querySelectorAll(
            "tbody tr"
        );

    rows.forEach(
        (row, index) => {

            row.style.opacity = "0";

            row.style.transform =
                "translateY(15px)";

            setTimeout(() => {

                row.style.transition =
                    "all .5s ease";

                row.style.opacity = "1";

                row.style.transform =
                    "translateY(0)";

            }, index * 120);

        }
    );

}

animateTableRows();

/* ==========================================
   RANDOM DEMO ALERTS
========================================== */

setInterval(() => {

    const random =
        Math.floor(
            Math.random() * 10
        );

    if (random === 5) {

        triggerEmergencyAlert();

    }

}, 30000);

/* ==========================================
   COMMAND CENTER STARTUP
========================================== */

console.log(
    "LifeLine AI National Command Center Online"
);