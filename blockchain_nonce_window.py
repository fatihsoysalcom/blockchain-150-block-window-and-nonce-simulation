import time

class Transaction:
    def __init__(self, tx_id, sender_nonce, instruction_zero=False):
        self.tx_id = tx_id
        self.sender_nonce = sender_nonce
        self.instruction_zero = instruction_zero

class BlockchainSimulator:
    def __init__(self):
        self.current_block = 0
        self.mempool = {}
        # Rule window threshold mentioned in the article
        self.window_limit = 150

    def submit_transaction(self, tx, current_sender_nonce):
        # Simulating the 150-block window rule & nonce advance check
        # "The 150-block window ends unless the nonce advance is instruction zero"
        tx_entry = {
            "tx": tx,
            "submitted_at_block": self.current_block,
            "expected_nonce": current_sender_nonce
        }
        self.mempool[tx.tx_id] = tx_entry
        print(f"[Block {self.current_block}] Tx {tx.tx_id} submitted. Nonce: {tx.sender_nonce}, Instruction Zero: {tx.instruction_zero}")

    def mine_blocks(self, count):
        print(f"\n--- Mining {count} blocks ---")
        self.current_block += count
        self.evaluate_mempool()

    def evaluate_mempool(self):
        expired_txs = []
        for tx_id, entry in self.mempool.items():
            block_age = self.current_block - entry["submitted_at_block"]
            tx = entry["tx"]
            
            # Check if 150-block window has been exceeded
            if block_age > self.window_limit:
                # Apply the rule: window ends UNLESS nonce advance is instruction zero
                if tx.instruction_zero:
                    print(f"-> Tx {tx_id} exceeded {self.window_limit} blocks, BUT saved by Instruction Zero nonce advance.")
                else:
                    print(f"-> EXPIRED: Tx {tx_id} exceeded {self.window_limit}-block window without instruction zero!")
                    expired_txs.append(tx_id)
            else:
                print(f"-> ACTIVE: Tx {tx_id} is within window ({block_age}/{self.window_limit} blocks).")

        # Clean up expired transactions
        for tx_id in expired_txs:
            del self.mempool[tx_id]

if __name__ == "__main__":
    sim = BlockchainSimulator()

    # Test Case 1: Standard transaction exceeding window without instruction zero
    tx1 = Transaction(tx_id="TX_STANDARD", sender_nonce=5, instruction_zero=False)
    sim.submit_transaction(tx1, current_sender_nonce=5)

    # Test Case 2: Transaction exceeding window WITH instruction zero advance
    tx2 = Transaction(tx_id="TX_SPECIAL", sender_nonce=6, instruction_zero=True)
    sim.submit_transaction(tx2, current_sender_nonce=6)

    # Advance blocks past the 150-block threshold
    sim.mine_blocks(151)

    print("\nSimulation completed successfully.")
