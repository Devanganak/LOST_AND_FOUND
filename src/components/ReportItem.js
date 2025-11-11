import React, { useState } from 'react';
import './ReportItem.css';

function ReportItem() {
  const [itemType, setItemType] = useState('lost');
  const [formData, setFormData] = useState({
    title: '',
    description: '',
    location: '',
    image: null
  });

  const handleChange = (e) => {
    if (e.target.name === 'image') {
      setFormData({ ...formData, image: e.target.files[0] });
    } else {
      setFormData({ ...formData, [e.target.name]: e.target.value });
    }
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    const data = new FormData();
    data.append('title', formData.title);
    data.append('description', formData.description);
    data.append('location', formData.location);
    data.append('image', formData.image);

    const res = await fetch(`http://localhost:5000/report/${itemType}`, {
      method: 'POST',
      body: data
    });

    const result = await res.json();
    alert(result.message);
  };

  return (
    <div className="report-container">
      <h2>Report Lost or Found Item</h2>
      <select onChange={(e) => setItemType(e.target.value)}>
        <option value="lost">Lost</option>
        <option value="found">Found</option>
      </select>

      <form onSubmit={handleSubmit}>
        <input type="text" name="title" placeholder="Item title" onChange={handleChange} required />
        <input type="text" name="location" placeholder="Location" onChange={handleChange} required />
        <textarea name="description" placeholder="Description" onChange={handleChange} required />
        <input type="file" name="image" onChange={handleChange} />
        <button type="submit">Submit</button>
      </form>
    </div>
  );
}

export default ReportItem;
