import { MapContainer, TileLayer, Marker, Popup } from "react-leaflet";

/**
 * Component: MapView
 * Author: Michael Tamatey
 * Date: 2025-10-28
 *
 * Purpose:
 * Renders a geographic visualization of hydrometric stations using Leaflet maps.
 * Displays each station as a clickable marker based on its latitude and longitude.
 * When a marker is selected, the associated station object is passed to the parent
 * component for detailed display and flow data retrieval.
 *
 * Responsibilities:
 * - Render a Leaflet map centered over Canada at an appropriate zoom level
 * - Plot hydrometric station locations dynamically based on props provided
 * - Handle station click events and propagate selection upward
 *
 * Props:
 * - stations: Array of station objects including name and geographic coordinates
 * - onSelectStation: Callback function invoked when a marker is clicked
 *
 * Context:
 * Part of the Erode AI full-stack challenge for hydrometric data exploration,
 * providing a spatial-based user interaction entry point.
 */

const MapView = ({ stations, onSelectStation }) => {
  return (
    <MapContainer
      center={[56, -106]}
      zoom={4}
      className="w-full h-full rounded-lg"
    >
      <TileLayer
        url="https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png"
      />
      {stations.map((st) => (
        <Marker
          key={st.station_number}
          position={[st.latitude, st.longitude]}
          eventHandlers={{
            click: () => onSelectStation(st),
          }}
        >
          <Popup>{st.station_name}</Popup>
        </Marker>
      ))}
    </MapContainer>
  );
};

export default MapView;
