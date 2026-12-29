
<!DOCTYPE html>
<html lang="en">

<head>

    <meta charset="UTF-8">

    <meta name="viewport"
          content="width=device-width, initial-scale=1.0">

    <title>LoanMate AI Assistant</title>

    <style>

        * {
            box-sizing: border-box;
            margin: 0;
            padding: 0;
        }

        body {
            font-family: Arial, sans-serif;

            min-height: 100vh;

            background:
                linear-gradient(
                    135deg,
                    #eff6ff,
                    #f8fafc,
                    #eef2ff
                );

            color: #1e293b;
        }


        /* ================================
           HEADER
        ================================= */

        .header {

            background:
                linear-gradient(
                    135deg,
                    #0f172a,
                    #1d4ed8
                );

            color: white;

            padding: 22px 40px;
        }


        .header-content {

            max-width: 1100px;

            margin: auto;

            display: flex;

            justify-content: space-between;

            align-items: center;

            gap: 20px;
        }


        .header h1 {

            font-size: 27px;
        }


        .header p {

            margin-top: 5px;

            color: #cbd5e1;

            font-size: 14px;
        }


        .back-btn {

            text-decoration: none;

            color: white;

            background:
                rgba(255,255,255,0.12);

            padding: 11px 17px;

            border-radius: 9px;

            font-weight: bold;

            transition: 0.2s;
        }


        .back-btn:hover {

            background:
                rgba(255,255,255,0.22);
        }


        /* ================================
           MAIN CONTAINER
        ================================= */

        .container {

            width: 92%;

            max-width: 900px;

            margin: 45px auto;
        }


        .assistant-card {

            background: white;

            border-radius: 22px;

            padding: 35px;

            box-shadow:
                0 15px 40px
                rgba(15, 23, 42, 0.12);
        }


        /* ================================
           HERO
        ================================= */

        .hero {

            text-align: center;

            margin-bottom: 30px;
        }


        .robot {

            font-size: 65px;

            margin-bottom: 5px;
        }


        .hero h2 {

            margin-top: 10px;

            font-size: 28px;

            color: #0f172a;
        }


        .hero p {

            margin-top: 8px;

            color: #64748b;

            line-height: 1.6;
        }


        /* ================================
           ONLINE STATUS
        ================================= */

        .status {

            display: inline-flex;

            align-items: center;

            gap: 7px;

            margin-top: 14px;

            padding: 7px 12px;

            border-radius: 20px;

            background: #ecfdf5;

            color: #047857;

            font-size: 13px;

            font-weight: bold;
        }


        .status-dot {

            width: 8px;

            height: 8px;

            background: #10b981;

            border-radius: 50%;

            display: inline-block;
        }


        /* ================================
           QUESTION BOX
        ================================= */

        .question-box {

            margin-top: 25px;
        }


        .question-label {

            display: block;

            margin-bottom: 9px;

            font-weight: bold;

            color: #334155;
        }


        textarea {

            width: 100%;

            min-height: 120px;

            padding: 16px;

            border:
                1px solid #cbd5e1;

            border-radius: 13px;

            font-size: 15px;

            font-family: Arial, sans-serif;

            resize: vertical;

            outline: none;

            transition: 0.2s;
        }


        textarea:focus {

            border-color: #2563eb;

            box-shadow:
                0 0 0 4px
                rgba(37,99,235,0.10);
        }


        /* ================================
           ASK BUTTON
        ================================= */

        .ask-btn {

            width: 100%;

            margin-top: 15px;

            padding: 15px;

            border: none;

            border-radius: 12px;

            background:
                linear-gradient(
                    135deg,
                    #2563eb,
                    #4f46e5
                );

            color: white;

            font-size: 16px;

            font-weight: bold;

            cursor: pointer;

            transition: 0.2s;
        }


        .ask-btn:hover {

            transform:
                translateY(-1px);

            box-shadow:
                0 8px 20px
                rgba(37,99,235,0.25);
        }


        .ask-btn:active {

            transform:
                translateY(0);
        }


        /* ================================
           AI RESPONSE
        ================================= */

        .response {

            margin-top: 30px;

            padding: 22px;

            background: #eff6ff;

            border-left:
                5px solid #2563eb;

            border-radius: 12px;

            line-height: 1.7;

            white-space: pre-wrap;
        }


        .response-title {

            font-weight: bold;

            color: #1e3a8a;

            margin-bottom: 10px;

            font-size: 17px;
        }


        .response-text {

            color: #334155;

            font-size: 15px;
        }


        /* ================================
           EXAMPLES
        ================================= */

        .examples {

            margin-top: 30px;
        }


        .examples h3 {

            margin-bottom: 15px;

            color: #0f172a;
        }


        .example-grid {

            display: grid;

            grid-template-columns:
                repeat(2, 1fr);

            gap: 12px;
        }


        .example {

            padding: 14px;

            background: #f8fafc;

            border:
                1px solid #e2e8f0;

            border-radius: 10px;

            color: #475569;

            font-size: 14px;

            cursor: pointer;

            transition: 0.2s;
        }


        .example:hover {

            background: #eff6ff;

            border-color: #93c5fd;

            color: #1d4ed8;

            transform:
                translateY(-1px);
        }


        /* ================================
           DISCLAIMER
        ================================= */

        .disclaimer {

            margin-top: 25px;

            font-size: 12px;

            color: #64748b;

            text-align: center;

            line-height: 1.6;
        }


        /* ================================
           LOADING
        ================================= */

        .loading {

            display: inline-flex;

            align-items: center;

            gap: 8px;
        }


        .loading-dot {

            width: 8px;

            height: 8px;

            border-radius: 50%;

            background: #2563eb;

            animation:
                loading 1.2s infinite;
        }


        .loading-dot:nth-child(2) {

            animation-delay: 0.2s;
        }


        .loading-dot:nth-child(3) {

            animation-delay: 0.4s;
        }


        @keyframes loading {

            0%,
            80%,
            100% {

                opacity: 0.3;

                transform:
                    translateY(0);
            }

            40% {

                opacity: 1;

                transform:
                    translateY(-4px);
            }
        }


        /* ================================
           MOBILE
        ================================= */

        @media(max-width:600px) {

            .header {

                padding: 20px;
            }


            .header-content {

                flex-direction: column;

                align-items: flex-start;

                gap: 15px;
            }


            .assistant-card {

                padding: 22px;
            }


            .hero h2 {

                font-size: 23px;
            }


            .example-grid {

                grid-template-columns: 1fr;
            }

        }

    </style>

</head>


<body>


    <!-- ==========================================
         HEADER
    =========================================== -->

    <div class="header">

        <div class="header-content">

            <div>

                <h1>
                    🤖 Smart Loan AI Assistant
                </h1>

                <p>
                    Your personal loan information assistant
                </p>

            </div>


            <a
                href="{{ url_for('index') }}"
                class="back-btn"
            >
                ← Back to Analyzer
            </a>

        </div>

    </div>


    <!-- ==========================================
         MAIN
    =========================================== -->

    <div class="container">

        <div class="assistant-card">


            <!-- HERO -->

            <div class="hero">

                <div class="robot">
                    🤖
                </div>


                <h2>
                    Hello, {{ username }}!
                </h2>


                <p>
                    Ask LoanMate anything about general loan
                    eligibility, EMI, credit score,
                    affordability and repayment.
                </p>


                <div class="status">

                    <span class="status-dot"></span>

                    LoanMate AI — Online

                </div>

            </div>


            <!-- ======================================
                 QUESTION FORM
            ======================================= -->

            <form
                method="POST"
                action="{{ url_for('ai_assistant') }}"
                id="aiForm"
            >

                <div class="question-box">

                    <label
                        for="message"
                        class="question-label"
                    >
                        💬 Ask LoanMate
                    </label>


                    <textarea
                        id="message"
                        name="message"
                        placeholder="Example: How can I improve my chances of getting a loan?"
                        required
                    >{{ user_message or "" }}</textarea>


                    <button
                        type="submit"
                        class="ask-btn"
                        id="askButton"
                    >
                        🤖 Ask AI Assistant
                    </button>

                </div>

            </form>


            <!-- ======================================
                 AI RESPONSE
            ======================================= -->

            {% if ai_response %}

            <div class="response">

                <div class="response-title">

                    🤖 LoanMate AI

                </div>


                <div class="response-text">

                    {{ ai_response }}

                </div>

            </div>

            {% endif %}


            <!-- ======================================
                 EXAMPLES
            ======================================= -->

            <div class="examples">

                <h3>
                    💡 Try asking
                </h3>


                <div class="example-grid">


                    <div
                        class="example"
                        onclick="useExample(this)"
                    >
                        📊 What affects loan eligibility?
                    </div>


                    <div
                        class="example"
                        onclick="useExample(this)"
                    >
                        💳 What is a good credit score?
                    </div>


                    <div
                        class="example"
                        onclick="useExample(this)"
                    >
                        💰 How is EMI calculated?
                    </div>


                    <div
                        class="example"
                        onclick="useExample(this)"
                    >
                        📈 What is loan affordability?
                    </div>


                    <div
                        class="example"
                        onclick="useExample(this)"
                    >
                        🏦 What factors affect loan approval?
                    </div>


                    <div
                        class="example"
                        onclick="useExample(this)"
                    >
                        💡 How can I improve my loan eligibility?
                    </div>

                </div>

            </div>


            <!-- ======================================
                 RECENT APPLICATION
            ======================================= -->

            {% if latest_application %}

            <div class="response">

                <div class="response-title">

                    📊 Your Latest Loan Analysis

                </div>


                <div class="response-text">

                    <strong>Applicant ID:</strong>
                    {{ latest_application.get("applicant_id", "N/A") }}

                    <br><br>


                    <strong>Risk Score:</strong>
                    {{ latest_application.get("risk_score", "N/A") }}

                    <br><br>


                    <strong>Classification:</strong>
                    {{ latest_application.get("classification", "N/A") }}

                    <br><br>


                    <strong>Recommendation:</strong>
                    {{ latest_application.get("recommendation", "N/A") }}

                </div>

            </div>

            {% endif %}


            <!-- ======================================
                 DISCLAIMER
            ======================================= -->

            <div class="disclaimer">

                ⚠️ LoanMate provides general educational
                information only. It does not guarantee
                loan approval. Actual eligibility and
                approval depend on the lender's policies.

            </div>


        </div>

    </div>


    <!-- ==========================================
         JAVASCRIPT
    =========================================== -->

    <script>

        function useExample(element) {

            const textarea =
                document.getElementById("message");

            const text =
                element.innerText
                    .replace(
                        /^[^\w]+/,
                        ""
                    )
                    .trim();

            textarea.value = text;

            textarea.focus();
        }


        const form =
            document.getElementById("aiForm");


        const button =
            document.getElementById("askButton");


        form.addEventListener(
            "submit",
            function () {

                button.disabled = true;

                button.innerHTML = `
                    <span class="loading">
                        Thinking
                        <span class="loading-dot"></span>
                        <span class="loading-dot"></span>
                        <span class="loading-dot"></span>
                    </span>
                `;

            }
        );


        const textarea =
            document.getElementById("message");


        textarea.addEventListener(
            "keydown",
            function (event) {

                if (
                    event.key === "Enter" &&
                    !event.shiftKey
                ) {

                    event.preventDefault();

                    form.submit();

                }

            }
        );

    </script>


</body>

</html>

