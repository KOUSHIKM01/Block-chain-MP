"""
Main entry point for the Blockchain application.
This script starts both the web frontend and the core blockchain mining process.
"""
import sys
import os
from multiprocessing import Process, Manager

# Add project root to sys path
current_dir = os.path.dirname(os.path.abspath(__file__))
sys.path.append(current_dir)

from Blockchain.Frontend.run import main as run_frontend
from Blockchain.Backend.core.blockchain import Blockchain

def start_blockchain():
    """Starts the application components."""
    print("Welcome to Python Blockchain from Scratch!")
    print("Starting Web Application and Blockchain Node...")
    
    with Manager() as manager:
        # Create shared state between web server and mining process
        utxos = manager.dict()
        MemPool = manager.dict()

        # Start the Flask web application in a separate process
        webapp = Process(target=run_frontend, args=(utxos, MemPool))
        webapp.start()

        # Instantiate and run the core blockchain
        blockchain = Blockchain(utxos, MemPool)
        try:
            blockchain.main()
        except KeyboardInterrupt:
            print("\nShutting down gracefully...")
            webapp.terminate()
            webapp.join()
            sys.exit(0)

if __name__ == "__main__":
    start_blockchain()
