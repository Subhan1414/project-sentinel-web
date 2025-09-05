# app/blockchain_audit.py
import hashlib
from datetime import datetime

class BlockchainAudit:
    def __init__(self):
        self.chain = []
        self.create_genesis_block()
        
    def create_genesis_block(self):
        genesis_block = {
            'index': 0,
            'timestamp': datetime.now().isoformat(),
            'data': 'Genesis Block',
            'previous_hash': '0',
            'hash': self.calculate_hash(0, '0', 'Genesis Block')
        }
        self.chain.append(genesis_block)
    
    def add_audit_event(self, event_data):
        previous_block = self.chain[-1]
        new_block = {
            'index': len(self.chain),
            'timestamp': datetime.now().isoformat(),
            'data': event_data,
            'previous_hash': previous_block['hash'],
            'hash': self.calculate_hash(len(self.chain), previous_block['hash'], event_data)
        }
        self.chain.append(new_block)
        return new_block
    
    def calculate_hash(self, index, previous_hash, data):
        value = f"{index}{previous_hash}{data}".encode()
        return hashlib.sha256(value).hexdigest()
    
    def get_chain_info(self):
        return {
            'chain_length': len(self.chain),
            'last_block_hash': self.chain[-1]['hash'],
            'tamper_proof': True
        }

# THIS LINE MUST BE AT THE BOTTOM
blockchain_audit = BlockchainAudit()