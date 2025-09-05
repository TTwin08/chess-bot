import os
import logging
import chess
import chess.engine
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

# Setup logging
logging.basicConfig(format='%(asctime)s - %(name)s - %(levelname)s - %(message)s', level=logging.INFO)
logger = logging.getLogger(__name__)

# Render.com will provide this environment variable
TELEGRAM_TOKEN = os.environ.get('TELEGRAM_BOT_TOKEN')

class ChessBot:
    def __init__(self):
        self.engine = chess.engine.SimpleEngine.popen_uci("./stockfish")
    
    async def start(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        await update.message.reply_text("🤖 ကြိုဆိုပါတယ်! Render.com ပေါ်က Chess Bot!")
    
    async def analyze(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        try:
            if context.args:
                fen = " ".join(context.args)
                board = chess.Board(fen)
                analysis = await self.engine.analyse(board, chess.engine.Limit(time=2.0))
                best_move = board.san(analysis['pv'][0])
                await update.message.reply_text(f"🎯 Best move: {best_move}")
            else:
                await update.message.reply_text("Usage: /analyze rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR")
        except Exception as e:
            await update.message.reply_text(f"❌ Error: {str(e)}")

def main():
    application = Application.builder().token(TELEGRAM_TOKEN).build()
    bot = ChessBot()
    
    application.add_handler(CommandHandler("start", bot.start))
    application.add_handler(CommandHandler("analyze", bot.analyze))
    
    print("Bot is running on Render!")
    application.run_polling()

if __name__ == "__main__":
    main()