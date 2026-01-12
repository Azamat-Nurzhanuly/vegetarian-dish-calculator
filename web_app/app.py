import io
import mimetypes
import os
import re
from typing import Any, Dict, List, Optional, Tuple

import requests
import streamlit as st

st.set_page_config(page_title="Vegetarian Dishes", layout="centered")

st.title("Upload PDFs / Images to API")
st.write("Upload one or more PDF/images, send them to your API, and display items + total.")

api_url = os.getenv("API_URL")

uploaded_files = st.file_uploader(
  "Choose PDF or image files",
  type=["pdf", "png", "jpg", "jpeg"],
  accept_multiple_files=True,
)


def guess_mime(fname: str) -> str:
  mime, _ = mimetypes.guess_type(fname)
  return mime or "application/octet-stream"


def parse_response_json(obj: Any) -> Tuple[List[Dict[str, Any]], Optional[float]]:
  items_raw: List[Any] = []
  total: Optional[float] = None

  if isinstance(obj, dict):
    if "items" in obj and isinstance(obj["items"], list):
      items_raw = obj["items"]
    elif "results" in obj and isinstance(obj["results"], list):
      items_raw = obj["results"]
    else:
      numeric_mapping = {k: v for k, v in obj.items() if isinstance(v, (int, float))}
      if numeric_mapping:
        items_raw = [{"name": k, "value": v} for k, v in numeric_mapping.items()]
      if "total" in obj and isinstance(obj["total"], (int, float)):
        total = float(obj["total"])
  elif isinstance(obj, list):
    items_raw = obj

  normalized: List[Dict[str, Any]] = []
  for it in items_raw:
    if isinstance(it, dict):
      name = it.get("name") or it.get("label") or it.get("title") or ""
      value = None
      for k in ("value", "price", "amount", "total"):
        if k in it and isinstance(it[k], (int, float)):
          value = float(it[k])
          break
      if value is None:
        for v in it.values():
          if isinstance(v, (int, float)):
            value = float(v)
            break
      normalized.append({"name": name, "value": value})
    elif isinstance(it, (int, float)):
      normalized.append({"name": "", "value": float(it)})
    elif isinstance(it, str):
      m = re.search(r"([-+]?\d*\.\d+|\d+)", it)
      val = float(m.group(0)) if m else None
      normalized.append({"name": it, "value": val})
    else:
      normalized.append({"name": str(it), "value": None})

  if total is None:
    s = 0.0
    has_numeric = False
    for n in normalized:
      v = n.get("value")
      if isinstance(v, (int, float)):
        s += float(v)
        has_numeric = True
    total = s if has_numeric else None

  return normalized, total


def build_files_payload(files) -> List[Tuple[str, Tuple[str, io.BytesIO, str]]]:
  payload = []
  for up in files:
    content = up.read()
    payload.append(
      ("files", (up.name, io.BytesIO(content), guess_mime(up.name)))
    )
  return payload


if st.button("Upload & Process"):
  if not uploaded_files:
    st.warning("Please select at least one file.")
  elif not api_url:
    st.warning("Please enter the API endpoint URL.")
  else:
    try:
      files_payload = build_files_payload(uploaded_files)
      with st.spinner("Sending files to API..."):
        resp = requests.post(f"{api_url}/process-menu", files=files_payload, timeout=3000)
      if resp.status_code != 200:
        st.error(f"API returned status {resp.status_code}")
        try:
          st.json(resp.json())
        except Exception:
          st.text(resp.text)
      else:
        try:
          data = resp.json()
        except ValueError:
          st.error("Response is not valid JSON")
          st.text(resp.text)
          st.stop()

        items, total = parse_response_json(data)

        st.subheader("Raw API response")
        st.json(data)

        st.subheader("Parsed items")
        if items:
          rows = [{"name": it.get("name", ""), "value": it.get("value")} for it in items]
          st.table(rows)
        else:
          st.info("No items parsed from response.")

        if total is not None:
          st.metric("Total", f"{total}")
        else:
          st.info("Could not compute total from response.")
    except requests.exceptions.RequestException as e:
      st.error(f"Request failed: {e}")
