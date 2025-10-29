import Chart from "../chart/Chart";

/**
 * Component: StationDetail
 * Author: Michael Tamatey
 * Date: 2025-10-28
 *
 * Purpose:
 * Displays detailed information about a user-selected hydrometric station,
 * including metadata such as name, province, and geographic coordinates.
 * When flow data is available, an annual summary (max, min, and mean values)
 * is calculated and presented to the user. A time-series chart of daily flow
 * measurements is rendered beneath the summary for clearer visualization.
 *
 * Responsibilities:
 * - Accepts a selected station and corresponding flow data from parent component (Home.jsx)
 * - Shows a placeholder message if no station is currently selected
 * - Computes annual flow statistics from provided daily flow dataset
 * - Renders Chart component to visualize hydrologic behavior over time
 *
 * Props:
 * - station: Object containing station metadata (station_number, station_name, province, etc.)
 * - flowData: Array of objects representing daily flow measurements (date, flow)
 *
 * Context:
 * Integral to Erode AI’s hydrometric viewer demo, enabling interaction and discovery
 * of meaningful water resource insights when a station is selected on the map.
 */

const StationDetail = ({ station, flowData }) => {
  if (!station) return <p className="text-gray-400">Select a station on the map</p>;

  const hasFlow = flowData && flowData.length > 0;
  let maxFlow, minFlow, avgFlow;

  if (hasFlow) {
    const values = flowData.map((d) => d.flow);
    maxFlow = Math.max(...values).toFixed(2);
    minFlow = Math.min(...values).toFixed(2);
    avgFlow = (values.reduce((a, b) => a + b, 0) / values.length).toFixed(2);
  }

  return (
    <div className="p-4 shadow-md border rounded-md bg-white">
      <h3 className="text-xl font-bold">{station.station_name}</h3>
      <p>Province: {station.province}</p>
      <p>Lat: {station.latitude}</p>
      <p>Lon: {station.longitude}</p>

      {/* Annual Summary */}
      {hasFlow && (
        <div className="bg-gray-50 border rounded-md p-3 mt-4 text-sm">
          <h4 className="font-semibold mb-1">Annual Flow Summary</h4>
          <p><strong>Max:</strong> {maxFlow} m³/s</p>
          <p><strong>Min:</strong> {minFlow} m³/s</p>
          <p><strong>Mean:</strong> {avgFlow} m³/s</p>
        </div>
      )}

      <div className="mt-4">
        <Chart data={flowData} />
      </div>
    </div>
  );
};

export default StationDetail;