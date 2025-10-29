import { BrowserRouter as Router, Routes, Route } from "react-router-dom";
import Home from "./home/Home";


/**
 * Component: App
 * Author: Michael Tamatey
 * Date: 2025-10-28
 *
 * Purpose:
 * Root component responsible for configuring client-side routing.
 * Acts as the application entry point and defines the top-level route
 * structure using React Router. Currently loads the Home dashboard page
 * where users interact with the hydrometric map and flow visualization.
 * 
 */

function App() {
  return (
    <Router>
      <Routes>
        <Route path="/" element={<Home />} />
      </Routes>
    </Router>
  );
}

export default App;
