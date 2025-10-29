const BASE_URL = "http://127.0.0.1:8000/api";

/**
 * Service Module: API Helpers
 * Author: Michael Tamatey
 * Date: 2025-10-28
 *
 * Purpose:
 * Centralizes communication between the frontend and Django backend API.
 * Provides reusable helper functions for fetching hydrometric stations and
 * related hydrological flow data for visualization and analysis.
 *
 * Responsibilities:
 * - Abstract HTTP requests away from React UI components
 * - Ensure consistent API URL usage throughout the application
 * - Return parsed JSON responses for downstream consumption
 *
 * Functions:
 * - getStations(): Fetch a list of hydrometric stations to plot on the map
 * - getDailyFlows(stationNumber, year): Fetch daily flow data for a selected station
 *
 * Context:
 * Supports the hydrometric dashboard requirements for Erode AI’s full-stack challenge,
 * enabling efficient and maintainable data access patterns.
 */

export async function getStations() {
  const res = await fetch(`${BASE_URL}/stations/`);
  return res.json();
}

export async function getDailyFlows(stationNumber, year = 2024) {
  const res = await fetch(
    `${BASE_URL}/stations/${stationNumber}/daily-flows/?year=${year}`
  );
  return res.json();
}