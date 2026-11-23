const buttons = document.querySelectorAll(".switch button");
const panels = document.querySelectorAll(".device-panel");

buttons.forEach(button => {

    button.addEventListener("click", function () {

        // Remove active class from all buttons
        buttons.forEach(btn => btn.classList.remove("active"));

        // Activate selected button
        this.classList.add("active");

        // Hide all panels
        panels.forEach(panel => panel.hidden = true);

        // Display selected panel
        const target = this.dataset.target;

        document.getElementById(target).hidden = false;

    });

});
const checkboxes = document.querySelectorAll(".task-checkbox");

checkboxes.forEach(checkbox => {

    checkbox.addEventListener("change", function () {

        if (this.checked) {

            const row = this.closest("tr");
            const dueDate = row.querySelector(".due-date");

            const frequency = this.dataset.frequency;

            let date = new Date(dueDate.textContent);

            switch (frequency) {

                case "weekly":
                    date.setDate(date.getDate() + 7);
                    break;

                case "monthly":
                    date = addMonths(date, 1);
                    break;

                case "half-yearly":
                    date = addMonths(date, 6);
                    break;

                case "yearly":
                    date = addMonths(date, 12);
                    break;
            }

            dueDate.textContent = formatDate(date);

        }

    });

});


function addMonths(date, months) {

    const day = date.getDate();
    const result = new Date(date);

    result.setDate(1);
    result.setMonth(result.getMonth() + months);

    const lastDay = new Date(
        result.getFullYear(),
        result.getMonth() + 1,
        0
    ).getDate();

    result.setDate(Math.min(day, lastDay));

    return result;
}


function formatDate(date) {

    return date.toLocaleDateString("en-GB", {
        day: "2-digit",
        month: "short",
        year: "numeric"
    });

}