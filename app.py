from flask import Flask, request, jsonify, render_template
import heapq
import math

# --- METRO ALGORITHM DATA & FUNCTIONS ---

# Global data structures (populated by init function)
GRAPH = {}
STATION_LINES = {}
FARE_CHART = {
    "PCMC Bhavan": {"PCMC Bhavan": 0, "Sant Tukaram Nagar": 10, "Bhosari (Nashik Phata)": 15, "Kasarwadi": 15, "Phugewadi": 20, "Dapodi": 25, "Bopodi": 25, "Khadki": 25, "Range Hills": 25, "Shivaji Nagar": 30, "Pune District Court": 30, "Kasba Peth": 30, "Mandai": 30, "Swargate": 30, "Vanaz": 35, "Anand Nagar": 35, "Ideal Colony": 35, "Nal Stop": 35, "Garware College": 35, "Deccan Gymkhana": 35, "Chhatrapati Sambhaji Udyan": 35, "PMC Bhavan": 35, "Mangalwar Peth": 35, "Pune Railway Station": 35, "Ruby Hall Clinic": 35, "Bund Garden": 35, "Yerawada": 35, "Kalyani Nagar": 35, "Ramwadi": 35},
    "Sant Tukaram Nagar": {"PCMC Bhavan": 10, "Sant Tukaram Nagar": 0, "Bhosari (Nashik Phata)": 10, "Kasarwadi": 15, "Phugewadi": 15, "Dapodi": 20, "Bopodi": 20, "Khadki": 25, "Range Hills": 25, "Shivaji Nagar": 30, "Pune District Court": 30, "Kasba Peth": 30, "Mandai": 30, "Swargate": 30, "Vanaz": 35, "Anand Nagar": 35, "Ideal Colony": 35, "Nal Stop": 35, "Garware College": 35, "Deccan Gymkhana": 35, "Chhatrapati Sambhaji Udyan": 35, "PMC Bhavan": 35, "Mangalwar Peth": 35, "Pune Railway Station": 35, "Ruby Hall Clinic": 35, "Bund Garden": 35, "Yerawada": 35, "Kalyani Nagar": 35, "Ramwadi": 35},
    "Bhosari (Nashik Phata)": {"PCMC Bhavan": 15, "Sant Tukaram Nagar": 10, "Bhosari (Nashik Phata)": 0, "Kasarwadi": 10, "Phugewadi": 15, "Dapodi": 20, "Bopodi": 25, "Khadki": 25, "Range Hills": 30, "Shivaji Nagar": 30, "Pune District Court": 30, "Kasba Peth": 30, "Mandai": 30, "Swargate": 30, "Vanaz": 35, "Anand Nagar": 35, "Ideal Colony": 35, "Nal Stop": 35, "Garware College": 35, "Deccan Gymkhana": 35, "Chhatrapati Sambhaji Udyan": 35, "PMC Bhavan": 35, "Mangalwar Peth": 35, "Pune Railway Station": 35, "Ruby Hall Clinic": 35, "Bund Garden": 35, "Yerawada": 35, "Kalyani Nagar": 30, "Ramwadi": 35},
    "Kasarwadi": {"PCMC Bhavan": 15, "Sant Tukaram Nagar": 15, "Bhosari (Nashik Phata)": 10, "Kasarwadi": 0, "Phugewadi": 10, "Dapodi": 15, "Bopodi": 20, "Khadki": 20, "Range Hills": 25, "Shivaji Nagar": 30, "Pune District Court": 30, "Kasba Peth": 30, "Mandai": 30, "Swargate": 30, "Vanaz": 35, "Anand Nagar": 35, "Ideal Colony": 35, "Nal Stop": 35, "Garware College": 35, "Deccan Gymkhana": 35, "Chhatrapati Sambhaji Udyan": 35, "PMC Bhavan": 35, "Mangalwar Peth": 35, "Pune Railway Station": 35, "Ruby Hall Clinic": 35, "Bund Garden": 35, "Yerawada": 35, "Kalyani Nagar": 35, "Ramwadi": 35},
    "Phugewadi": {"PCMC Bhavan": 20, "Sant Tukaram Nagar": 15, "Bhosari (Nashik Phata)": 15, "Kasarwadi": 10, "Phugewadi": 0, "Dapodi": 10, "Bopodi": 15, "Khadki": 15, "Range Hills": 25, "Shivaji Nagar": 30, "Pune District Court": 30, "Kasba Peth": 30, "Mandai": 30, "Swargate": 30, "Vanaz": 30, "Anand Nagar": 30, "Ideal Colony": 30, "Nal Stop": 30, "Garware College": 30, "Deccan Gymkhana": 30, "Chhatrapati Sambhaji Udyan": 30, "PMC Bhavan": 30, "Mangalwar Peth": 30, "Pune Railway Station": 30, "Ruby Hall Clinic": 30, "Bund Garden": 30, "Yerawada": 30, "Kalyani Nagar": 30, "Ramwadi": 30},
    "Dapodi": {"PCMC Bhavan": 25, "Sant Tukaram Nagar": 20, "Bhosari (Nashik Phata)": 20, "Kasarwadi": 15, "Phugewadi": 10, "Dapodi": 0, "Bopodi": 10, "Khadki": 15, "Range Hills": 25, "Shivaji Nagar": 30, "Pune District Court": 30, "Kasba Peth": 30, "Mandai": 30, "Swargate": 30, "Vanaz": 25, "Anand Nagar": 25, "Ideal Colony": 25, "Nal Stop": 25, "Garware College": 25, "Deccan Gymkhana": 25, "Chhatrapati Sambhaji Udyan": 25, "PMC Bhavan": 25, "Mangalwar Peth": 30, "Pune Railway Station": 30, "Ruby Hall Clinic": 30, "Bund Garden": 30, "Yerawada": 30, "Kalyani Nagar": 30, "Ramwadi": 30},
    "Bopodi": {"PCMC Bhavan": 25, "Sant Tukaram Nagar": 20, "Bhosari (Nashik Phata)": 25, "Kasarwadi": 20, "Phugewadi": 15, "Dapodi": 10, "Bopodi": 0, "Khadki": 10, "Range Hills": 20, "Shivaji Nagar": 25, "Pune District Court": 25, "Kasba Peth": 25, "Mandai": 25, "Swargate": 25, "Vanaz": 25, "Anand Nagar": 25, "Ideal Colony": 25, "Nal Stop": 25, "Garware College": 25, "Deccan Gymkhana": 25, "Chhatrapati Sambhaji Udyan": 25, "PMC Bhavan": 25, "Mangalwar Peth": 30, "Pune Railway Station": 30, "Ruby Hall Clinic": 30, "Bund Garden": 30, "Yerawada": 30, "Kalyani Nagar": 30, "Ramwadi": 30},
    "Khadki": {"PCMC Bhavan": 25, "Sant Tukaram Nagar": 25, "Bhosari (Nashik Phata)": 25, "Kasarwadi": 20, "Phugewadi": 15, "Dapodi": 15, "Bopodi": 10, "Khadki": 0, "Range Hills": 15, "Shivaji Nagar": 20, "Pune District Court": 20, "Kasba Peth": 25, "Mandai": 25, "Swargate": 25, "Vanaz": 25, "Anand Nagar": 25, "Ideal Colony": 25, "Nal Stop": 20, "Garware College": 20, "Deccan Gymkhana": 20, "Chhatrapati Sambhaji Udyan": 20, "PMC Bhavan": 20, "Mangalwar Peth": 25, "Pune Railway Station": 25, "Ruby Hall Clinic": 25, "Bund Garden": 25, "Yerawada": 30, "Kalyani Nagar": 30, "Ramwadi": 30},
    "Range Hills": {"PCMC Bhavan": 30, "Sant Tukaram Nagar": 25, "Bhosari (Nashik Phata)": 30, "Kasarwadi": 25, "Phugewadi": 25, "Dapodi": 25, "Bopodi": 20, "Khadki": 15, "Range Hills": 0, "Shivaji Nagar": 10, "Pune District Court": 15, "Kasba Peth": 20, "Mandai": 20, "Swargate": 25, "Vanaz": 20, "Anand Nagar": 20, "Ideal Colony": 20, "Nal Stop": 15, "Garware College": 15, "Deccan Gymkhana": 15, "Chhatrapati Sambhaji Udyan": 15, "PMC Bhavan": 15, "Mangalwar Peth": 20, "Pune Railway Station": 25, "Ruby Hall Clinic": 25, "Bund Garden": 25, "Yerawada": 25, "Kalyani Nagar": 30, "Ramwadi": 30},
    "Shivaji Nagar": {"PCMC Bhavan": 30, "Sant Tukaram Nagar": 30, "Bhosari (Nashik Phata)": 30, "Kasarwadi": 30, "Phugewadi": 30, "Dapodi": 30, "Bopodi": 25, "Khadki": 20, "Range Hills": 10, "Shivaji Nagar": 0, "Pune District Court": 10, "Kasba Peth": 15, "Mandai": 15, "Swargate": 20, "Vanaz": 15, "Anand Nagar": 15, "Ideal Colony": 15, "Nal Stop": 15, "Garware College": 10, "Deccan Gymkhana": 10, "Chhatrapati Sambhaji Udyan": 10, "PMC Bhavan": 10, "Mangalwar Peth": 15, "Pune Railway Station": 20, "Ruby Hall Clinic": 20, "Bund Garden": 20, "Yerawada": 20, "Kalyani Nagar": 25, "Ramwadi": 25},
    "Pune District Court": {"PCMC Bhavan": 30, "Sant Tukaram Nagar": 30, "Bhosari (Nashik Phata)": 30, "Kasarwadi": 30, "Phugewadi": 30, "Dapodi": 30, "Bopodi": 25, "Khadki": 20, "Range Hills": 15, "Shivaji Nagar": 10, "Pune District Court": 0, "Kasba Peth": 10, "Mandai": 10, "Swargate": 15, "Vanaz": 20, "Anand Nagar": 20, "Ideal Colony": 20, "Nal Stop": 15, "Garware College": 15, "Deccan Gymkhana": 10, "Chhatrapati Sambhaji Udyan": 10, "PMC Bhavan": 10, "Mangalwar Peth": 10, "Pune Railway Station": 15, "Ruby Hall Clinic": 15, "Bund Garden": 20, "Yerawada": 20, "Kalyani Nagar": 25, "Ramwadi": 25},
    "Kasba Peth": {"PCMC Bhavan": 30, "Sant Tukaram Nagar": 30, "Bhosari (Nashik Phata)": 30, "Kasarwadi": 30, "Phugewadi": 30, "Dapodi": 30, "Bopodi": 25, "Khadki": 25, "Range Hills": 20, "Shivaji Nagar": 15, "Pune District Court": 10, "Kasba Peth": 0, "Mandai": 10, "Swargate": 15, "Vanaz": 25, "Anand Nagar": 25, "Ideal Colony": 25, "Nal Stop": 20, "Garware College": 15, "Deccan Gymkhana": 15, "Chhatrapati Sambhaji Udyan": 15, "PMC Bhavan": 15, "Mangalwar Peth": 10, "Pune Railway Station": 15, "Ruby Hall Clinic": 15, "Bund Garden": 20, "Yerawada": 20, "Kalyani Nagar": 25, "Ramwadi": 25},
    "Mandai": {"PCMC Bhavan": 30, "Sant Tukaram Nagar": 30, "Bhosari (Nashik Phata)": 30, "Kasarwadi": 30, "Phugewadi": 30, "Dapodi": 30, "Bopodi": 25, "Khadki": 25, "Range Hills": 20, "Shivaji Nagar": 15, "Pune District Court": 10, "Kasba Peth": 10, "Mandai": 0, "Swargate": 10, "Vanaz": 25, "Anand Nagar": 25, "Ideal Colony": 25, "Nal Stop": 20, "Garware College": 20, "Deccan Gymkhana": 15, "Chhatrapati Sambhaji Udyan": 15, "PMC Bhavan": 15, "Mangalwar Peth": 15, "Pune Railway Station": 15, "Ruby Hall Clinic": 20, "Bund Garden": 20, "Yerawada": 20, "Kalyani Nagar": 25, "Ramwadi": 25},
    "Swargate": {"PCMC Bhavan": 30, "Sant Tukaram Nagar": 30, "Bhosari (Nashik Phata)": 30, "Kasarwadi": 30, "Phugewadi": 30, "Dapodi": 30, "Bopodi": 25, "Khadki": 25, "Range Hills": 25, "Shivaji Nagar": 20, "Pune District Court": 15, "Kasba Peth": 15, "Mandai": 10, "Swargate": 0, "Vanaz": 25, "Anand Nagar": 25, "Ideal Colony": 25, "Nal Stop": 20, "Garware College": 20, "Deccan Gymkhana": 20, "Chhatrapati Sambhaji Udyan": 20, "PMC Bhavan": 20, "Mangalwar Peth": 20, "Pune Railway Station": 25, "Ruby Hall Clinic": 25, "Bund Garden": 25, "Yerawada": 25, "Kalyani Nagar": 30, "Ramwadi": 30},
    "Vanaz": {"PCMC Bhavan": 35, "Sant Tukaram Nagar": 35, "Bhosari (Nashik Phata)": 35, "Kasarwadi": 35, "Phugewadi": 30, "Dapodi": 25, "Bopodi": 25, "Khadki": 25, "Range Hills": 20, "Shivaji Nagar": 15, "Pune District Court": 20, "Kasba Peth": 25, "Mandai": 25, "Swargate": 25, "Vanaz": 0, "Anand Nagar": 10, "Ideal Colony": 10, "Nal Stop": 10, "Garware College": 15, "Deccan Gymkhana": 20, "Chhatrapati Sambhaji Udyan": 25, "PMC Bhavan": 25, "Mangalwar Peth": 30, "Pune Railway Station": 30, "Ruby Hall Clinic": 35, "Bund Garden": 35, "Yerawada": 35, "Kalyani Nagar": 35, "Ramwadi": 35},
    "Anand Nagar": {"PCMC Bhavan": 35, "Sant Tukaram Nagar": 35, "Bhosari (Nashik Phata)": 35, "Kasarwadi": 35, "Phugewadi": 30, "Dapodi": 25, "Bopodi": 25, "Khadki": 25, "Range Hills": 20, "Shivaji Nagar": 15, "Pune District Court": 20, "Kasba Peth": 25, "Mandai": 25, "Swargate": 25, "Vanaz": 10, "Anand Nagar": 0, "Ideal Colony": 10, "Nal Stop": 10, "Garware College": 15, "Deccan Gymkhana": 20, "Chhatrapati Sambhaji Udyan": 20, "PMC Bhavan": 25, "Mangalwar Peth": 30, "Pune Railway Station": 30, "Ruby Hall Clinic": 30, "Bund Garden": 35, "Yerawada": 35, "Kalyani Nagar": 35, "Ramwadi": 35},
    "Ideal Colony": {"PCMC Bhavan": 35, "Sant Tukaram Nagar": 35, "Bhosari (Nashik Phata)": 35, "Kasarwadi": 30, "Phugewadi": 30, "Dapodi": 25, "Bopodi": 25, "Khadki": 25, "Range Hills": 20, "Shivaji Nagar": 15, "Pune District Court": 20, "Kasba Peth": 25, "Mandai": 25, "Swargate": 25, "Vanaz": 10, "Anand Nagar": 10, "Ideal Colony": 0, "Nal Stop": 10, "Garware College": 10, "Deccan Gymkhana": 15, "Chhatrapati Sambhaji Udyan": 20, "PMC Bhavan": 25, "Mangalwar Peth": 25, "Pune Railway Station": 30, "Ruby Hall Clinic": 30, "Bund Garden": 35, "Yerawada": 35, "Kalyani Nagar": 35, "Ramwadi": 35},
    "Nal Stop": {"PCMC Bhavan": 35, "Sant Tukaram Nagar": 35, "Bhosari (Nashik Phata)": 35, "Kasarwadi": 30, "Phugewadi": 30, "Dapodi": 25, "Bopodi": 25, "Khadki": 20, "Range Hills": 15, "Shivaji Nagar": 15, "Pune District Court": 15, "Kasba Peth": 20, "Mandai": 20, "Swargate": 20, "Vanaz": 10, "Anand Nagar": 10, "Ideal Colony": 10, "Nal Stop": 0, "Garware College": 10, "Deccan Gymkhana": 15, "Chhatrapati Sambhaji Udyan": 15, "PMC Bhavan": 20, "Mangalwar Peth": 25, "Pune Railway Station": 25, "Ruby Hall Clinic": 30, "Bund Garden": 30, "Yerawada": 35, "Kalyani Nagar": 35, "Ramwadi": 35},
    "Garware College": {"PCMC Bhavan": 35, "Sant Tukaram Nagar": 35, "Bhosari (Nashik Phata)": 35, "Kasarwadi": 30, "Phugewadi": 30, "Dapodi": 25, "Bopodi": 25, "Khadki": 20, "Range Hills": 15, "Shivaji Nagar": 10, "Pune District Court": 15, "Kasba Peth": 15, "Mandai": 20, "Swargate": 20, "Vanaz": 15, "Anand Nagar": 15, "Ideal Colony": 10, "Nal Stop": 10, "Garware College": 0, "Deccan Gymkhana": 10, "Chhatrapati Sambhaji Udyan": 15, "PMC Bhavan": 20, "Mangalwar Peth": 25, "Pune Railway Station": 25, "Ruby Hall Clinic": 30, "Bund Garden": 30, "Yerawada": 35, "Kalyani Nagar": 35, "Ramwadi": 35},
    "Deccan Gymkhana": {"PCMC Bhavan": 35, "Sant Tukaram Nagar": 35, "Bhosari (Nashik Phata)": 35, "Kasarwadi": 30, "Phugewadi": 30, "Dapodi": 25, "Bopodi": 25, "Khadki": 20, "Range Hills": 15, "Shivaji Nagar": 10, "Pune District Court": 10, "Kasba Peth": 15, "Mandai": 15, "Swargate": 20, "Vanaz": 20, "Anand Nagar": 20, "Ideal Colony": 15, "Nal Stop": 15, "Garware College": 10, "Deccan Gymkhana": 0, "Chhatrapati Sambhaji Udyan": 10, "PMC Bhavan": 15, "Mangalwar Peth": 20, "Pune Railway Station": 25, "Ruby Hall Clinic": 25, "Bund Garden": 30, "Yerawada": 30, "Kalyani Nagar": 35, "Ramwadi": 35},
    "Chhatrapati Sambhaji Udyan": {"PCMC Bhavan": 35, "Sant Tukaram Nagar": 35, "Bhosari (Nashik Phata)": 35, "Kasarwadi": 30, "Phugewadi": 30, "Dapodi": 25, "Bopodi": 25, "Khadki": 20, "Range Hills": 15, "Shivaji Nagar": 10, "Pune District Court": 10, "Kasba Peth": 15, "Mandai": 15, "Swargate": 20, "Vanaz": 25, "Anand Nagar": 20, "Ideal Colony": 20, "Nal Stop": 15, "Garware College": 15, "Deccan Gymkhana": 10, "Chhatrapati Sambhaji Udyan": 0, "PMC Bhavan": 10, "Mangalwar Peth": 15, "Pune Railway Station": 20, "Ruby Hall Clinic": 20, "Bund Garden": 25, "Yerawada": 30, "Kalyani Nagar": 30, "Ramwadi": 35},
    "PMC Bhavan": {"PCMC Bhavan": 35, "Sant Tukaram Nagar": 35, "Bhosari (Nashik Phata)": 35, "Kasarwadi": 30, "Phugewadi": 30, "Dapodi": 25, "Bopodi": 25, "Khadki": 20, "Range Hills": 15, "Shivaji Nagar": 10, "Pune District Court": 10, "Kasba Peth": 15, "Mandai": 15, "Swargate": 20, "Vanaz": 25, "Anand Nagar": 25, "Ideal Colony": 25, "Nal Stop": 20, "Garware College": 20, "Deccan Gymkhana": 15, "Chhatrapati Sambhaji Udyan": 10, "PMC Bhavan": 0, "Mangalwar Peth": 10, "Pune Railway Station": 15, "Ruby Hall Clinic": 20, "Bund Garden": 20, "Yerawada": 25, "Kalyani Nagar": 30, "Ramwadi": 30},
    "Mangalwar Peth": {"PCMC Bhavan": 35, "Sant Tukaram Nagar": 35, "Bhosari (Nashik Phata)": 35, "Kasarwadi": 30, "Phugewadi": 30, "Dapodi": 30, "Bopodi": 30, "Khadki": 25, "Range Hills": 20, "Shivaji Nagar": 15, "Pune District Court": 10, "Kasba Peth": 10, "Mandai": 15, "Swargate": 20, "Vanaz": 30, "Anand Nagar": 30, "Ideal Colony": 25, "Nal Stop": 25, "Garware College": 25, "Deccan Gymkhana": 20, "Chhatrapati Sambhaji Udyan": 15, "PMC Bhavan": 10, "Mangalwar Peth": 0, "Pune Railway Station": 10, "Ruby Hall Clinic": 15, "Bund Garden": 15, "Yerawada": 20, "Kalyani Nagar": 25, "Ramwadi": 25},
    "Pune Railway Station": {"PCMC Bhavan": 35, "Sant Tukaram Nagar": 35, "Bhosari (Nashik Phata)": 35, "Kasarwadi": 30, "Phugewadi": 30, "Dapodi": 30, "Bopodi": 30, "Khadki": 25, "Range Hills": 25, "Shivaji Nagar": 20, "Pune District Court": 15, "Kasba Peth": 15, "Mandai": 15, "Swargate": 25, "Vanaz": 30, "Anand Nagar": 30, "Ideal Colony": 30, "Nal Stop": 25, "Garware College": 25, "Deccan Gymkhana": 25, "Chhatrapati Sambhaji Udyan": 20, "PMC Bhavan": 15, "Mangalwar Peth": 10, "Pune Railway Station": 0, "Ruby Hall Clinic": 10, "Bund Garden": 10, "Yerawada": 15, "Kalyani Nagar": 20, "Ramwadi": 25},
    "Ruby Hall Clinic": {"PCMC Bhavan": 35, "Sant Tukaram Nagar": 35, "Bhosari (Nashik Phata)": 35, "Kasarwadi": 30, "Phugewadi": 30, "Dapodi": 30, "Bopodi": 30, "Khadki": 25, "Range Hills": 25, "Shivaji Nagar": 20, "Pune District Court": 15, "Kasba Peth": 15, "Mandai": 20, "Swargate": 25, "Vanaz": 35, "Anand Nagar": 30, "Ideal Colony": 30, "Nal Stop": 30, "Garware College": 30, "Deccan Gymkhana": 25, "Chhatrapati Sambhaji Udyan": 20, "PMC Bhavan": 20, "Mangalwar Peth": 15, "Pune Railway Station": 10, "Ruby Hall Clinic": 0, "Bund Garden": 10, "Yerawada": 10, "Kalyani Nagar": 15, "Ramwadi": 20},
    "Bund Garden": {"PCMC Bhavan": 35, "Sant Tukaram Nagar": 35, "Bhosari (Nashik Phata)": 35, "Kasarwadi": 30, "Phugewadi": 30, "Dapodi": 30, "Bopodi": 30, "Khadki": 25, "Range Hills": 25, "Shivaji Nagar": 20, "Pune District Court": 20, "Kasba Peth": 20, "Mandai": 20, "Swargate": 25, "Vanaz": 35, "Anand Nagar": 35, "Ideal Colony": 35, "Nal Stop": 30, "Garware College": 30, "Deccan Gymkhana": 30, "Chhatrapati Sambhaji Udyan": 25, "PMC Bhavan": 20, "Mangalwar Peth": 15, "Pune Railway Station": 10, "Ruby Hall Clinic": 10, "Bund Garden": 0, "Yerawada": 10, "Kalyani Nagar": 15, "Ramwadi": 20},
    "Yerawada": {"PCMC Bhavan": 35, "Sant Tukaram Nagar": 35, "Bhosari (Nashik Phata)": 35, "Kasarwadi": 30, "Phugewadi": 30, "Dapodi": 30, "Bopodi": 30, "Khadki": 30, "Range Hills": 25, "Shivaji Nagar": 20, "Pune District Court": 20, "Kasba Peth": 20, "Mandai": 20, "Swargate": 25, "Vanaz": 35, "Anand Nagar": 35, "Ideal Colony": 35, "Nal Stop": 30, "Garware College": 30, "Deccan Gymkhana": 30, "Chhatrapati Sambhaji Udyan": 30, "PMC Bhavan": 25, "Mangalwar Peth": 20, "Pune Railway Station": 15, "Ruby Hall Clinic": 10, "Bund Garden": 10, "Yerawada": 0, "Kalyani Nagar": 10, "Ramwadi": 15},
    "Kalyani Nagar": {"PCMC Bhavan": 35, "Sant Tukaram Nagar": 35, "Bhosari (Nashik Phata)": 35, "Kasarwadi": 30, "Phugewadi": 30, "Dapodi": 30, "Bopodi": 30, "Khadki": 30, "Range Hills": 30, "Shivaji Nagar": 25, "Pune District Court": 25, "Kasba Peth": 25, "Mandai": 25, "Swargate": 30, "Vanaz": 35, "Anand Nagar": 35, "Ideal Colony": 35, "Nal Stop": 35, "Garware College": 35, "Deccan Gymkhana": 35, "Chhatrapati Sambhaji Udyan": 30, "PMC Bhavan": 30, "Mangalwar Peth": 25, "Pune Railway Station": 20, "Ruby Hall Clinic": 15, "Bund Garden": 15, "Yerawada": 10, "Kalyani Nagar": 0, "Ramwadi": 10},
    "Ramwadi": {"PCMC Bhavan": 35, "Sant Tukaram Nagar": 35, "Bhosari (Nashik Phata)": 35, "Kasarwadi": 30, "Phugewadi": 30, "Dapodi": 30, "Bopodi": 30, "Khadki": 30, "Range Hills": 30, "Shivaji Nagar": 25, "Pune District Court": 25, "Kasba Peth": 25, "Mandai": 25, "Swargate": 30, "Vanaz": 35, "Anand Nagar": 35, "Ideal Colony": 35, "Nal Stop": 35, "Garware College": 35, "Deccan Gymkhana": 35, "Chhatrapati Sambhaji Udyan": 35, "PMC Bhavan": 30, "Mangalwar Peth": 25, "Pune Railway Station": 25, "Ruby Hall Clinic": 20, "Bund Garden": 20, "Yerawada": 15, "Kalyani Nagar": 10, "Ramwadi": 0}
}
# Constants for line names
COLOR_PURPLE = "Purple Line" 
COLOR_AQUA = "Aqua Line"
COLOR_YELLOW = "Unknown Line"

def add_edge(a, b, dist_km, line_name, bidir=True):
    """Adds a directional edge and populates the line map."""
    GRAPH.setdefault(a, []).append((b, dist_km))
    if bidir:
        GRAPH.setdefault(b, []).append((a, dist_km))
    STATION_LINES[a] = line_name
    STATION_LINES[b] = line_name

def create_line_segment(stations, total_distance_km, line_name):
    """Calculates average inter-station distance and creates edges for a segment."""
    num_segments = len(stations) - 1
    if num_segments <= 0: return
    avg_dist = total_distance_km / num_segments
    for i in range(len(stations) - 1):
        add_edge(stations[i], stations[i+1], avg_dist, line_name)

def dijkstra(start, dest):
    """Finds the shortest distance route using Dijkstra's algorithm."""
    pq = [(0.0, start)]
    dist = {start: 0.0}
    parent = {}
    
    while pq:
        d, station = heapq.heappop(pq)
        if station == dest: break
        if d > dist.get(station, float('inf')): continue

        for nbr, edge_km in GRAPH.get(station, []):
            nd = d + edge_km
            if nd < dist.get(nbr, float('inf')):
                dist[nbr] = nd
                parent[nbr] = station
                heapq.heappush(pq, (nd, nbr))
    
    if dest not in dist: return float('inf'), []
        
    path = []
    cur = dest
    while cur in parent or cur == start:
        path.append(cur)
        if cur == start: break
        if cur not in parent: break
        cur = parent[cur]
        
    path.reverse()
    
    if path and path[0] == start:
          return dist[dest], path
    
    return float('inf'), []

def fare_from_chart(start, dest):
    """Looks up the fare directly from the official FARE_CHART."""
    if start == dest: return 0
    return FARE_CHART.get(start, {}).get(dest, "N/A")

def time_estimate_minutes(distance_km):
    """Estimates time based on average metro speed plus buffer time for stops."""
    hours = distance_km / 34.0 
    buffer_minutes = math.ceil(distance_km / 1.5) 
    return max(1, math.ceil(hours * 60) + buffer_minutes)

def format_route(path):
    """Formats the path to show line segments and necessary interchanges."""
    if not path: return []
    route_segments = []
    current_line = None
    current_segment = []

    for station in path:
        station_line = STATION_LINES.get(station, COLOR_YELLOW)
        display_line = station_line
        
        if current_line is None:
            current_line = display_line
            current_segment.append(station)
        elif display_line == current_line:
            current_segment.append(station)
        else:
            route_segments.append((current_line, " -> ".join(current_segment)))
            current_line = display_line
            current_segment = [station]
    
    if current_segment:
        route_segments.append((current_line, " -> ".join(current_segment)))
    
    return route_segments

def smart_normalize(raw_input):
    """Normalizes input station name to match keys in the GRAPH."""
    if raw_input in GRAPH: return raw_input
    for key in GRAPH.keys():
        if key.lower() == raw_input.lower(): return key
    normalized = ' '.join(word.capitalize() for word in raw_input.split())
    if normalized in GRAPH: return normalized
    return None

def initialize_network():
    """Builds the metro graph and station lines data."""
    
    purple_stations = ["PCMC Bhavan", "Sant Tukaram Nagar", "Bhosari (Nashik Phata)", "Kasarwadi", "Phugewadi", "Dapodi", "Bopodi", "Khadki", "Range Hills", "Shivaji Nagar", "Pune District Court", "Kasba Peth", "Mandai", "Swargate"]
    create_line_segment(purple_stations[0:5], 5.87, COLOR_PURPLE)
    create_line_segment(purple_stations[4:11], 8.03, COLOR_PURPLE)
    create_line_segment(purple_stations[10:14], 3.33, COLOR_PURPLE)

    
    aqua_stations = ["Vanaz", "Anand Nagar", "Ideal Colony", "Nal Stop", "Garware College", "Deccan Gymkhana", "Chhatrapati Sambhaji Udyan", "PMC Bhavan", "Pune District Court", "Mangalwar Peth", "Pune Railway Station", "Ruby Hall Clinic", "Bund Garden", "Yerawada", "Kalyani Nagar", "Ramwadi"]
    create_line_segment(aqua_stations[0:5], 4.35, COLOR_AQUA)
    create_line_segment(aqua_stations[4:12], 5.45, COLOR_AQUA)
    create_line_segment(aqua_stations[11:16], 5.94, COLOR_AQUA)

# --- FLASK APPLICATION ---
app = Flask(__name__)
initialize_network() # Build the network when the app starts

@app.route('/')
def index():
    # Renders the HTML page located in the 'templates' folder
    return render_template('index.html')

@app.route('/calculate_route', methods=['POST'])
def calculate_route():
    """API endpoint to calculate the route details."""
    try:
        data = request.get_json()
        source_raw = data.get('source')
        dest_raw = data.get('destination')

        s = smart_normalize(source_raw)
        t = smart_normalize(dest_raw)

        if s is None or t is None:
            return jsonify({'error': 'One or both stations not found.'}), 400

        dist, path = dijkstra(s, t)

        if dist == float('inf'):
            return jsonify({'error': 'No route found between the selected stations.'}), 404
            
        fare = fare_from_chart(s, t)
        minutes = time_estimate_minutes(dist)
        segments = format_route(path)

        # Prepare route segments for frontend consumption
        route_details = []
        for i, (line, stations) in enumerate(segments):
            is_line_change = i > 0 and line != segments[i-1][0]
            
            route_details.append({
                'step': i + 1,
                'line': line.replace(" Line", ""),
                'stations': stations.split(' -> '),
                'is_interchange': is_line_change
            })

        return jsonify({
            'source': s,
            'destination': t,
            'distance_km': f"{dist:.2f}",
            'time_min': minutes,
            'fare_rs': fare,
            'route_segments': route_details
        })

    except Exception as e:
        return jsonify({'error': f'An internal error occurred: {str(e)}'}), 500

if __name__ == '__main__':
    # Flask will automatically use the functions above
    app.run(debug=True)