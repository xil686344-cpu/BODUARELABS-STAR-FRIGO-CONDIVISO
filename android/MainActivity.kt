package dev.boduarelabs.frigo

import android.app.Activity
import android.os.Bundle
import android.widget.*
import org.json.JSONArray
import org.json.JSONObject
import java.io.File

class MainActivity : Activity() {
    private lateinit var file: File
    private lateinit var adapter: ArrayAdapter<String>
    private val rows = mutableListOf<String>()

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        file = File(filesDir, "frigo-condiviso.json")
        val layout = LinearLayout(this).apply { orientation = LinearLayout.VERTICAL }
        val nameInput = EditText(this).apply { hint = "Alimento" }
        val qtyInput = EditText(this).apply { hint = "Quantità" }
        val expiryInput = EditText(this).apply { hint = "Scad. AAAA-MM-GG" }
        val addBtn = Button(this).apply { text = "Aggiungi" }
        val list = ListView(this)
        adapter = ArrayAdapter(this, android.R.layout.simple_list_item_1, rows)
        list.adapter = adapter
        addBtn.setOnClickListener {
            val n = nameInput.text.toString()
            if (n.isNotBlank()) {
                appendItem(n, qtyInput.text.toString(), expiryInput.text.toString())
                nameInput.text.clear(); qtyInput.text.clear(); expiryInput.text.clear()
            }
        }
        list.setOnItemLongClickListener { _, _, pos, _ ->
            removeItem(pos); true
        }
        layout.addView(nameInput); layout.addView(qtyInput)
        layout.addView(expiryInput); layout.addView(addBtn); layout.addView(list)
        setContentView(layout)
        refresh()
    }

    private fun readAll(): JSONArray {
        if (!file.exists()) return JSONArray()
        return try { JSONArray(file.readText()) } catch (e: Exception) { JSONArray() }
    }

    private fun refresh() {
        rows.clear()
        val a = readAll()
        for (i in 0 until a.length()) {
            val o = a.getJSONObject(i)
            rows.add("${o.optString("name")} · ${o.optString("qty")} · scade ${o.optString("expiry", "-")}")
        }
        adapter.notifyDataSetChanged()
    }

    private fun appendItem(name: String, qty: String, expiry: String) {
        val a = readAll()
        a.put(JSONObject().put("name", name).put("qty", qty).put("expiry", expiry).put("box", "casa"))
        file.writeText(a.toString())
        refresh()
        Toast.makeText(this, "Aggiunto (tieni premuto per 'preso')", Toast.LENGTH_SHORT).show()
    }

    private fun removeItem(pos: Int) {
        val a = readAll()
        val b = JSONArray()
        for (i in 0 until a.length()) if (i != pos) b.put(a.getJSONObject(i))
        file.writeText(b.toString())
        refresh()
    }
}
