-- =====================================================================
--  encadres.lua — système d'encadrés de la collection (sortie PDF)
--
--  1. Encadrés à titre :
--       ::: {.methode titre="Chercher un équilibre"}
--       ...
--       :::
--     Classes reconnues : methode, attention, retenir, interpretation,
--     application, enonce, critique, donnees, vivante, passerelles,
--     reperes. L'attribut titre est facultatif.
--
--  2. Frise « Repères historiques » :
--       ::: {.reperes}
--       ::: {.jalon an="1838" lieu="Paris"}
--       Texte du jalon.
--       :::
--       ::: {.sources}
--       Cournot (1838) ; ...
--       :::
--       :::
--
--  3. Portrait :
--       ::: {.portrait nom="Alfred Marshall" dates="1842 – 1924"
--            lieux="Londres, Cambridge" initiales="AM"
--            image="images/portraits/marshall.jpg" index="Marshall, Alfred"
--            credit="Photo ..., domaine public"}
--       Texte.
--       ::: {.plusloin}
--       Références.
--       :::
--       :::
--
--  4. Épigraphe : ::: {.epigraphe} ... :::
--
--  5. Code : les blocs R et Python deviennent « Entrée R » et
--     « Entrée Python » ; les sorties texte deviennent « Sortie ».
--
--  Hors LaTeX (HTML, etc.), le filtre ne touche à rien.
-- =====================================================================

if not FORMAT:match("latex") and not FORMAT:match("pdf") then
  return {}
end

local simples = {
  methode = true, attention = true, retenir = true, interpretation = true,
  application = true, enonce = true, critique = true, donnees = true,
  vivante = true, passerelles = true, reperes = true,
}

local function brut(s)
  return pandoc.RawBlock("latex", s)
end

-- Un attribut (titre, nom...) écrit en Markdown devient du LaTeX.
local function vers_latex(s)
  if s == nil or s == "" then return "" end
  local doc = pandoc.read(s, "markdown")
  local blocs = {}
  for _, b in ipairs(doc.blocks) do
    if b.t == "Para" then b = pandoc.Plain(b.content) end
    blocs[#blocs + 1] = b
  end
  local t = pandoc.write(pandoc.Pandoc(blocs), "latex")
  return (t:gsub("%s+$", ""))
end

-- Commande à un argument de texte : \cmd{...}. Si le contenu tient en
-- un paragraphe, tout est écrit sur une seule ligne (pas de saut de
-- paragraphe parasite) ; les citations restent des citations.
local function commande(debut, blocs)
  if #blocs == 1 and (blocs[1].t == "Para" or blocs[1].t == "Plain") then
    local inl = pandoc.List({ pandoc.RawInline("latex", debut) })
    inl:extend(blocs[1].content)
    inl:insert(pandoc.RawInline("latex", "}"))
    return pandoc.Plain(inl)
  end
  local res = pandoc.List({ pandoc.RawBlock("latex", debut) })
  res:extend(blocs)
  res:insert(pandoc.RawBlock("latex", "}"))
  return res
end

local function envelopper(debut, blocs, fin)
  local res = pandoc.List({ brut(debut) })
  res:extend(blocs)
  res:insert(brut(fin))
  return res
end

local function a_classe(el, c)
  return el.classes:includes(c)
end

function Div(el)
  -- Sorties texte des cellules de code
  if a_classe(el, "cell-output-stdout") or a_classe(el, "cell-output-stderr") then
    return envelopper("\\begin{sortie}", el.content, "\\end{sortie}")
  end

  -- Jalon d'une frise
  if a_classe(el, "jalon") then
    local an = vers_latex(el.attributes["an"])
    local lieu = vers_latex(el.attributes["lieu"])
    return commande("\\jalon{" .. an .. "}{" .. lieu .. "}{", el.content)
  end

  -- Sources d'une frise
  if a_classe(el, "sources") then
    return commande("\\sourcesfrise{", el.content)
  end

  -- « Pour aller plus loin » (portrait, encadré d'actualité)
  if a_classe(el, "plusloin") then
    local c = el.attributes["couleur"]
    local opt = ""
    if c and c ~= "" then opt = "[" .. c .. "]" end
    return commande("\\pourplusloin" .. opt .. "{", el.content)
  end

  -- Portrait
  if a_classe(el, "portrait") then
    local a = el.attributes
    local debut = "\\begin{portrait}{" .. vers_latex(a["nom"]) .. "}{"
      .. vers_latex(a["dates"]) .. "}{" .. vers_latex(a["lieux"]) .. "}{"
      .. (a["initiales"] or "") .. "}{" .. (a["image"] or "") .. "}"
    if a["index"] and a["index"] ~= "" then
      debut = debut .. "\\index{" .. a["index"] .. "}"
    end
    -- Crédit de l'image, en petits caractères sous le médaillon
    local credit = vers_latex(a["credit"])
    debut = "\\def\\portraitcredit{" .. credit .. "}" .. debut
    return envelopper(debut, el.content,
                      "\\end{portrait}\\def\\portraitcredit{}")
  end

  -- Épigraphe
  if a_classe(el, "epigraphe") then
    return envelopper("\\begin{epigraphe}", el.content, "\\end{epigraphe}")
  end

  -- Encadrés à titre
  for _, c in ipairs(el.classes) do
    if simples[c] then
      local titre = vers_latex(el.attributes["titre"])
      local debut = "\\begin{" .. c .. "}"
      if titre ~= "" then debut = debut .. "[{" .. titre .. "}]" end
      return envelopper(debut, el.content, "\\end{" .. c .. "}")
    end
  end
  return nil
end

function CodeBlock(el)
  if a_classe(el, "r") then
    return { brut("\\begin{entreeR}"), el, brut("\\end{entreeR}") }
  end
  if a_classe(el, "python") then
    return { brut("\\begin{entreePy}"), el, brut("\\end{entreePy}") }
  end
  return nil
end
