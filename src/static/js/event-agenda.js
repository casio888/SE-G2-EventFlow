document.addEventListener("DOMContentLoaded", function () {
    const form = document.getElementById("event-agenda-form");

    if (!form) {
        return;
    }

    const assignments = Array.from(form.querySelectorAll("[data-agenda-assignment]"));
    const contributionRows = Array.from(
        form.querySelectorAll("[data-contribution-id]"),
    );
    const slotDropzones = Array.from(form.querySelectorAll("[data-timeslot-dropzone]"));
    const unassignedDropzone = form.querySelector("[data-unassigned-dropzone]");
    const feedback = document.getElementById("agenda-feedback");

    function updateDisplay() {
        slotDropzones.forEach((dropzone) => {
            const assignedRows = assignments
                .filter((field) => field.value === dropzone.dataset.timeslotDropzone)
                .map((field) =>
                    contributionRows.find(
                        (row) =>
                            row.dataset.contributionId === field.dataset.contributionId,
                    ),
                );
            const names = assignedRows.map((row) =>
                row.querySelector("[data-contribution-name]").textContent.trim(),
            );
            dropzone.querySelector("[data-slot-status]").textContent = names.length
                ? names.join(", ")
                : "Beitrag hier ablegen";
        });

        assignments.forEach((field) => {
            const row = contributionRows.find(
                (item) => item.dataset.contributionId === field.dataset.contributionId,
            );
            const label = row.querySelector("[data-assignment-label]");
            const dropzone = slotDropzones.find(
                (zone) => zone.dataset.timeslotDropzone === field.value,
            );
            label.textContent = dropzone
                ? dropzone.dataset.timeslotLabel
                : "Nicht zugeordnet";
        });
    }

    function enableDropzone(dropzone, assign) {
        if (!dropzone) {
            return;
        }

        dropzone.addEventListener("dragover", (event) => {
            event.preventDefault();
            dropzone.classList.add("is-drag-over");
        });
        dropzone.addEventListener("dragleave", () => {
            dropzone.classList.remove("is-drag-over");
        });
        dropzone.addEventListener("drop", (event) => {
            event.preventDefault();
            dropzone.classList.remove("is-drag-over");
            const contributionId = event.dataTransfer.getData("text/plain");
            const field = assignments.find(
                (item) => item.dataset.contributionId === contributionId,
            );

            if (field) {
                assign(field);
            }
        });
    }

    slotDropzones.forEach((dropzone) => {
        enableDropzone(dropzone, (field) => {
            field.value = dropzone.dataset.timeslotDropzone;
            feedback.textContent = "";
            field.dispatchEvent(new Event("change", { bubbles: true }));
        });
    });

    enableDropzone(unassignedDropzone, (field) => {
        field.value = "";
        feedback.textContent = "";
        field.dispatchEvent(new Event("change", { bubbles: true }));
    });

    assignments.forEach((field) => field.addEventListener("change", updateDisplay));
    contributionRows.forEach((row) => {
        row.addEventListener("dragstart", (event) => {
            event.dataTransfer.effectAllowed = "move";
            event.dataTransfer.setData("text/plain", row.dataset.contributionId);
        });
    });

    updateDisplay();
});
