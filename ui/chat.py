import streamlit as st


def render_animated_bot() -> None:
    st.html(
        """
        <style>
        @keyframes rag-bot-float {
            0%, 100% { transform: translateY(0); }
            50% { transform: translateY(-7px); }
        }
        @keyframes rag-bot-blink {
            0%, 44%, 48%, 100% { transform: scaleY(1); }
            46% { transform: scaleY(0.12); }
        }
        @keyframes rag-bot-glow {
            0%, 100% { opacity: 0.55; }
            50% { opacity: 1; }
        }
        .rag-bot-stage {
            display: flex;
            align-items: center;
            justify-content: center;
            min-height: 132px;
            width: 100%;
        }
        .rag-bot {
            position: relative;
            width: 112px;
            height: 126px;
            animation: rag-bot-float 3s ease-in-out infinite;
        }
        .rag-bot-antenna {
            position: absolute;
            z-index: 1;
            top: 2px;
            left: 54px;
            width: 4px;
            height: 16px;
            border-radius: 4px;
            background: #75d9ff;
        }
        .rag-bot-antenna::before {
            position: absolute;
            top: -5px;
            left: -3px;
            width: 10px;
            height: 10px;
            border-radius: 50%;
            background: #c4f4ff;
            box-shadow: 0 0 12px #75d9ff;
            content: "";
            animation: rag-bot-glow 1.8s ease-in-out infinite;
        }
        .rag-bot-head {
            position: absolute;
            top: 16px;
            left: 14px;
            width: 84px;
            height: 68px;
            border: 3px solid #a9eaff;
            border-radius: 24px;
            background: linear-gradient(145deg, #6fd8ff, #3286df);
            box-shadow: 0 8px 20px #267ac755, inset 0 2px 3px #ffffff90;
        }
        .rag-bot-ear {
            position: absolute;
            top: 26px;
            width: 10px;
            height: 20px;
            border-radius: 6px;
            background: #63caff;
        }
        .rag-bot-ear-left { left: -8px; }
        .rag-bot-ear-right { right: -8px; }
        .rag-bot-face {
            position: absolute;
            top: 13px;
            left: 12px;
            display: flex;
            align-items: center;
            justify-content: center;
            gap: 16px;
            width: 54px;
            height: 38px;
            border: 2px solid #c1efff;
            border-radius: 15px;
            background: #14365e;
        }
        .rag-bot-eye {
            width: 7px;
            height: 10px;
            border-radius: 50%;
            background: #c5f7ff;
            box-shadow: 0 0 7px #8ceaff;
            animation: rag-bot-blink 4.8s infinite;
        }
        .rag-bot-mouth {
            position: absolute;
            bottom: 5px;
            left: 23px;
            width: 8px;
            height: 3px;
            border-radius: 4px;
            background: #70dcff;
        }
        .rag-bot-body {
            position: absolute;
            top: 81px;
            left: 30px;
            width: 52px;
            height: 34px;
            border: 2px solid #a9eaff;
            border-radius: 15px 15px 12px 12px;
            background: linear-gradient(145deg, #54c6f4, #2875c6);
            box-shadow: 0 5px 12px #267ac744;
        }
        .rag-bot-badge {
            position: absolute;
            top: 9px;
            left: 18px;
            width: 12px;
            height: 12px;
            border: 2px solid #c8f5ff;
            border-radius: 50%;
            background: #6de0e0;
            box-shadow: 0 0 8px #6de0e088;
        }
        .rag-bot-shadow {
            position: absolute;
            bottom: 3px;
            left: 24px;
            width: 64px;
            height: 9px;
            border-radius: 50%;
            background: #266ba633;
            filter: blur(3px);
        }
        @media (prefers-reduced-motion: reduce) {
            .rag-bot, .rag-bot-antenna::before, .rag-bot-eye {
                animation: none;
            }
        }
        </style>
        <div class="rag-bot-stage" aria-hidden="true">
            <div class="rag-bot">
                <div class="rag-bot-antenna"></div>
                <div class="rag-bot-ear rag-bot-ear-left"></div>
                <div class="rag-bot-ear rag-bot-ear-right"></div>
                <div class="rag-bot-head">
                    <div class="rag-bot-face">
                        <span class="rag-bot-eye"></span>
                        <span class="rag-bot-eye"></span>
                        <span class="rag-bot-mouth"></span>
                    </div>
                </div>
                <div class="rag-bot-body">
                    <div class="rag-bot-badge"></div>
                </div>
                <div class="rag-bot-shadow"></div>
            </div>
        </div>
        """
    )