import { BrowserRouter, Routes, Route } from "react-router-dom"
import Header from "./componennts/Header";
import Footer from "./componennts/Footer";
import Navbar from "./componennts/Navbar";
import { AuthProvider } from "./AuthContext";

import Home from "./pages/Home";
import Customers from "./pages/Customers";
import Materials from "./pages/Materials";
import Contact from "./pages/Contact";

import './App.css'

function App() {
  return (
    <AuthProvider>
      <BrowserRouter>
        <Header/>
        <Navbar/>
        <Routes>
          <Route path="/" element={<Home/>}/>
          <Route path="/account" element={<Customers/>}/>
          <Route path="/customers" element={<Customers/>}/>
          <Route path="/materials" element={<Materials/>}/>
          <Route path="/contact" element={<Contact/>}/>
        </Routes>
        <Footer/>
      </BrowserRouter>
    </AuthProvider>
  );
}
export default App;