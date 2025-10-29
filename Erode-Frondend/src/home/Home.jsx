import { useEffect, useState } from "react";
import MapView from "../components/map/MapView";
import StationDetail from "../components/station/StationDetail";
import { getStations, getDailyFlows } from "../services/api";

/**
 * Component: Home
 * Author: Michael Tamatey
 * Date: 2025-10-28
 *
 * Purpose:
 * Acts as the main application view responsible for orchestrating data flow
 * and coordinating interaction between the map and station detail panel.
 * Users can visually explore hydrometric stations on the map, select a station,
 * and analyze hydrological data including flow trends and summary statistics.
 *
 * Responsibilities:
 * - Fetch the subset of hydrometric station records from backend API
 * - Filter stations based on selected province
 * - Track the currently selected station and load its flow data dynamically
 * - Pass station information and flow data to child components for rendering
 * - Provide layout for the interactive dashboard interface
 *
 * State Managed:
 * - stations:       Complete dataset returned from backend
 * - filteredStations: Subset displayed based on active province filter
 * - selectedStation: Station chosen by clicking a marker on the map
 * - flowData:       Daily flow time-series for the selected station
 * - selectedProvince: Province currently used for UI filtering
 *
 * Context:
 * Entry point of the hydrometric explorer dashboard for Erode AI’s
 * climate-tech development assessment. Provides a cohesive user
 * experience for geospatial and environmental data visualization.
 */

const Home = () => {
  const [stations, setStations] = useState([]);
  const [filteredStations, setFilteredStations] = useState([]);
  const [selectedStation, setSelectedStation] = useState(null);
  const [flowData, setFlowData] = useState([]);
  const [selectedProvince, setSelectedProvince] = useState("ALL");

  useEffect(() => {
    getStations().then((data) => {
      setStations(data);
      setFilteredStations(data); // default: show all
    });
  }, []);

  useEffect(() => {
    if (selectedStation) {
      getDailyFlows(selectedStation.station_number).then(setFlowData);
    }
  }, [selectedStation]);

  const handleProvinceFilter = (province) => {
    setSelectedProvince(province);

    if (province === "ALL") {
      setFilteredStations(stations);
    } else {
      setFilteredStations(
        stations.filter((st) => st.province === province)
      );
    }
  };

  return (
    <div className="flex h-screen gap-4 p-4 bg-gray-100">

      <div className="w-2/3 flex flex-col">
        {/* Province Filter Dropdown */}
        <select
          className="border px-2 py-1 rounded mb-2 bg-white shadow"
          value={selectedProvince}
          onChange={(e) => handleProvinceFilter(e.target.value)}
        >
          <option value="ALL">All Provinces</option>
          <option value="ON">Ontario</option>
          <option value="QC">Quebec</option>
          <option value="BC">British Columbia</option>
          <option value="AB">Alberta</option>
          <option value="NB">New Brunswick</option>
          <option value="NS">Nova Scotia</option>
          <option value="PE">Prince Edward Island</option>
          <option value="MB">Manitoba</option>
          <option value="SK">Saskatchewan</option>
          <option value="NL">Newfoundland & Labrador</option>
        </select>

        <p className="text-sm text-gray-600 mb-2">
          Showing {filteredStations.length} stations
        </p>

        <MapView
          stations={filteredStations}
          onSelectStation={setSelectedStation}
        />
      </div>

      <div className="w-1/3 overflow-y-auto">
        <StationDetail station={selectedStation} flowData={flowData} />
      </div>

    </div>
  );
};

export default Home;
