const API_URL = "http://127.0.0.1:5000";

// HTML Elements
const paperForm = document.getElementById("paperForm");
const generateBtn = document.getElementById("generateBtn");
const loading = document.getElementById("loading");
const result = document.getElementById("result");
const questionsDiv = document.getElementById("questions");

// Generate Question Paper
paperForm.addEventListener("submit", async function (event) {

    event.preventDefault();

    // Get form values
    const subject = document.getElementById("subject").value.trim();
    const className = document.getElementById("className").value.trim();
    const topics = document.getElementById("topics").value.trim();
    const difficulty = document.getElementById("difficulty").value;

    const totalMarks = parseInt(
        document.getElementById("totalMarks").value
    );

    // Validate inputs
    if (!subject || !className || !topics || !difficulty || !totalMarks) {
        alert("Please fill all required fields.");
        return;
    }

    // Prepare backend request
    const requestData = {
        subject: subject,
        unit: className,
        topic: topics,
        difficulty: difficulty,
        count: 5,
        marks: 1
    };

    try {

        // Loading state
        generateBtn.disabled = true;
        generateBtn.textContent = "Generating...";
        loading.hidden = false;

        result.style.display = "none";
        questionsDiv.replaceChildren();

        // Send request to Flask backend
        const response = await fetch(
            `${API_URL}/generate-ai-questions`,
            {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify(requestData)
            }
        );

        const data = await response.json();

        if (!response.ok || !data.success) {
            throw new Error(
                data.error || "Question generation failed"
            );
        }

        if (!Array.isArray(data.questions) || data.questions.length === 0) {
            throw new Error("No questions received from AI.");
        }

        // Display generated questions
        data.questions.forEach((question, index) => {

            const questionCard = document.createElement("div");
            questionCard.className = "question-card";

            // Question heading
            const heading = document.createElement("h4");
            heading.textContent =
                `Question ${index + 1}: ${question.question || "Question unavailable"}`;

            questionCard.appendChild(heading);

            // Options heading
            const optionsTitle = document.createElement("p");
            optionsTitle.textContent = "Options:";
            questionCard.appendChild(optionsTitle);

            // Display options
            let options = question.options;

            if (typeof options === "string") {
                try {
                    options = JSON.parse(options);
                } catch {
                    options = [];
                }
            }

            if (Array.isArray(options)) {

                options.forEach((option, optionIndex) => {

                    const optionElement = document.createElement("p");
                    const letter = String.fromCharCode(65 + optionIndex);

                    const optionText =
                        typeof option === "object" && option !== null
                            ? option.text ?? option.option ?? JSON.stringify(option)
                            : option;

                    optionElement.textContent =
                        `${letter}. ${optionText}`;

                    questionCard.appendChild(optionElement);
                });

            } else if (options && typeof options === "object") {

                Object.entries(options).forEach(([key, value]) => {

                    const optionElement = document.createElement("p");

                    const optionText =
                        typeof value === "object" && value !== null
                            ? value.text ?? JSON.stringify(value)
                            : value;

                    optionElement.textContent =
                        `${key}. ${optionText}`;

                    questionCard.appendChild(optionElement);
                });

            } else {

                const warning = document.createElement("p");
                warning.textContent =
                    "Options are missing from the AI response.";

                questionCard.appendChild(warning);
            }

            // Correct answer
            const answer = document.createElement("p");
            answer.textContent =
                `Correct Answer: ${question.answer ?? "Not available"}`;

            questionCard.appendChild(answer);

            // Explanation
            const explanation = document.createElement("p");
            explanation.textContent =
                `Explanation: ${question.explanation ?? "Not available"}`;

            questionCard.appendChild(explanation);

            // Add question card
            questionsDiv.appendChild(questionCard);

        });

        // Show results
        result.style.display = "block";

    } catch (error) {

        console.error("Question Generation Error:", error);

        alert("Error: " + error.message);

    } finally {

        // Reset button
        generateBtn.disabled = false;
        generateBtn.textContent = "Generate Question Paper";

        loading.hidden = true;
    }

});