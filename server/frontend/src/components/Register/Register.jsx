import React, { useState } from 'react';
import Header from '../Header/Header';
import './Register.css';

export default function Register() {
  const [form, setForm] = useState({ userName: '', firstName: '', lastName: '', password: '' });
  const [message, setMessage] = useState('');
  const change = event => setForm({ ...form, [event.target.name]: event.target.value });
  async function submit(event) {
    event.preventDefault();
    const response = await fetch('/djangoapp/registration', {
      method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(form)
    });
    const result = await response.json();
    if (!response.ok) return setMessage(result.message || 'Registration failed.');
    sessionStorage.setItem('username', result.userName);
    sessionStorage.setItem('firstname', form.firstName);
    sessionStorage.setItem('lastname', form.lastName);
    window.location.href = '/';
  }
  return <><Header /><main className="register_panel"><h1>Sign up</h1>
    <form onSubmit={submit}>
      <label>Username<input name="userName" value={form.userName} onChange={change} required /></label>
      <label>First Name<input name="firstName" value={form.firstName} onChange={change} required /></label>
      <label>Last Name<input name="lastName" value={form.lastName} onChange={change} required /></label>
      <label>Password<input name="password" type="password" value={form.password} onChange={change} required /></label>
      <button type="submit">Sign up</button>
      {message && <p role="alert">{message}</p>}
    </form></main></>;
}

