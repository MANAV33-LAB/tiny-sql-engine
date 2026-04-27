import struct
from models import ROW_SIZE

PAGE_SIZE = 4096


HEADER_FORMAT = '<B I I' 
HEADER_SIZE = struct.calcsize(HEADER_FORMAT) 

LEAF_MAX_CELLS = (PAGE_SIZE - HEADER_SIZE) // ROW_SIZE 

class LeafNode:
    
    @staticmethod
    def initialize(page_bytearray):
        
        node_type = 1  
        num_cells = 0  
        next_leaf = 0  
        
        
        struct.pack_into(HEADER_FORMAT, page_bytearray, 0, node_type, num_cells, next_leaf)

    @staticmethod
    def get_num_cells(page_bytearray):
        return struct.unpack_from('<I', page_bytearray, offset=1)[0]

    @staticmethod
    def set_num_cells(page_bytearray, num_cells):
        
        struct.pack_into('<I', page_bytearray, 1, num_cells)

    @staticmethod
    def get_cell_offset(cell_index):
        
        return HEADER_SIZE + (cell_index * ROW_SIZE)

    @staticmethod
    def insert_row(page_bytearray, cell_index, serialized_row):
        
        offset = LeafNode.get_cell_offset(cell_index)
        page_bytearray[offset : offset + ROW_SIZE] = serialized_row
        
        
        current_cells = LeafNode.get_num_cells(page_bytearray)
        LeafNode.set_num_cells(page_bytearray, current_cells + 1)




INTERNAL_HEADER_FORMAT = '<B I I' 
INTERNAL_HEADER_SIZE = struct.calcsize(INTERNAL_HEADER_FORMAT)
INTERNAL_CELL_FORMAT = '<I I' # Key (ID), Left Child Page
INTERNAL_CELL_SIZE = struct.calcsize(INTERNAL_CELL_FORMAT)

class InternalNode:
    @staticmethod
    def initialize(page_bytearray):
        node_type = 0  # 0 = Internal Node (Directory)
        num_keys = 0
        right_child = 0
        struct.pack_into(INTERNAL_HEADER_FORMAT, page_bytearray, 0, node_type, num_keys, right_child)

    @staticmethod
    def get_num_keys(page_bytearray):
        return struct.unpack_from('<I', page_bytearray, offset=1)[0]

    @staticmethod
    def set_num_keys(page_bytearray, num_keys):
        struct.pack_into('<I', page_bytearray, 1, num_keys)

    @staticmethod
    def set_right_child(page_bytearray, page_num):
        struct.pack_into('<I', page_bytearray, 5, page_num)
        
    @staticmethod
    def get_right_child(page_bytearray):
        return struct.unpack_from('<I', page_bytearray, offset=5)[0]

    @staticmethod
    def get_cell_offset(cell_index):
        return INTERNAL_HEADER_SIZE + (cell_index * INTERNAL_CELL_SIZE)

    @staticmethod
    def insert_key_and_pointer(page_bytearray, cell_index, key, left_child_page):
        offset = InternalNode.get_cell_offset(cell_index)
        struct.pack_into(INTERNAL_CELL_FORMAT, page_bytearray, offset, key, left_child_page)
        
        current_keys = InternalNode.get_num_keys(page_bytearray)
        InternalNode.set_num_keys(page_bytearray, current_keys + 1)