"use strict";

const plan = document.querySelector("#plan");
const topics = Array.from(plan.querySelectorAll(".questions label"));
const progress = plan.querySelector("progress");

function updatePlan() {
    const profile = plan.elements.tipo.value;
    let count = 0;
    let reviewed = 0;
    for (const topic of topics) {
        topic.hidden = Boolean(topic.dataset.for && topic.dataset.for !== profile);
        if (!topic.hidden) {
            count++;
            if (topic.querySelector("input").checked) reviewed++;
        }
    }
    progress.max = count;
    progress.value = reviewed;
    document.querySelector("#perfil").textContent = "Perfil " + profile.split("").join(".");
    document.querySelector("#total").textContent = reviewed + " de " + count + " temas revisados";
}

plan.addEventListener("change", updatePlan);
plan.addEventListener("reset", () => requestAnimationFrame(updatePlan));
document.querySelector("#print").addEventListener("click", () => window.print());
window.addEventListener("pageshow", updatePlan);
updatePlan();

const preview = document.querySelector("#preview");
const scheme = preview.querySelector("#scheme");
scheme.addEventListener("click", () => {
    scheme.setAttribute("aria-pressed", String(preview.classList.toggle("night")));
});

const metrics = preview.querySelectorAll("[data-view]");
for (const metric of metrics) {
    metric.addEventListener("click", () => {
        for (const item of metrics) {
            const active = item === metric;
            item.setAttribute("aria-pressed", String(active));
            document.getElementById(item.dataset.view).hidden = !active;
        }
    });
}
