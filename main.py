#!/usr/bin/env python3
"""
Student Management System - Main Entry Point
"""
import sys
import os

# Add src directory to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from src.ui import run_app


def main():
    """Main function to start the application"""
    print("Iniciando Sistema de Gerenciamento de Alunos...")
    run_app()


if __name__ == "__main__":
    main()
