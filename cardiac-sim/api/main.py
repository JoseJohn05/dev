import asyncio
from fastapi import FastAPI, WebSocket, WebSocketDisconnect

try:
    from .sim import Engine
    from .alerts import Evaluator
    from .advisor import advise
except ImportError:
    from sim import Engine
    from alerts import Evaluator
    from advisor import advise

app = FastAPI()


@app.get("/")
def root():
    return {"status": "ok"}


@app.websocket("/ws")
async def stream(ws: WebSocket, speed: float = 1.0):
    await ws.accept()
    engine = Engine()
    evaluator = Evaluator()
    try:
        while True:
            vitals = engine.tick(0.5)
            await ws.send_json({"type": "vitals", "t": engine.t, "payload": vitals})
            for alert in evaluator.check(vitals, engine.t):
                await ws.send_json({"type": "alert", "t": engine.t, "payload": alert})
                if alert["level"] == "critical":
                    await ws.send_json(
                        {"type": "advice", "t": engine.t, "payload": advise(alert, vitals)}
                    )
            await asyncio.sleep(0.5 / speed)
    except WebSocketDisconnect:
        pass