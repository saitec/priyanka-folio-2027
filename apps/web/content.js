// All the pictures, captions and dates on the page live here. The headlines are in index.html.
// A picture is [file name in work/, caption]. Captions are Priyanka's own from the 2026 site, trimmed.

// Bottom to top. model is the see-through room that stands for the floor.
export const floors = [
  { id: "ground", name: "Ground", model: "m0", mood: "Quiet, Japandi, pale oak.",
    pics: [["m_gf_living", "Living. Warm oak, ivory stone, jade and pastel accents"], ["m_gf_kitchen", "Kitchen. Minimal cabinetry with timber worked in"], ["m_plan_gf", "Ground floor plan"]] },
  { id: "first", name: "First", model: "m1", mood: "Bronze, stone, burgundy.",
    pics: [["m_ff_dining", "Dining. Oak, stone, bronze and burgundy"], ["m_ff_bar", "Timber screens slide open to the bar"], ["m_palette", "The material palette"]] },
  { id: "second", name: "Second", model: "m2", mood: "Green stone, fluted walls.",
    pics: [["m_living2", "Living. Fluted walls add rhythm"], ["m_kitchen2", "Kitchen. Green veined stone as the focal point"], ["m_master", "Master bedroom. Layered materials, ambient light"], ["m_dining2", "Dining. Open shelving and sculptural art"], ["m_nook", "Reading nook. Curved joinery with planting built in"], ["m_foyer", "Entrance foyer. Timber, stone and a graphic floor"], ["m_lounge", "Lounge corner, framing the landscape outside"], ["m_bath", "Master bathroom. Green stone, fluted glass, warm timber"], ["m_plan_2f", "Second floor plan"]] },
  { id: "terrace", name: "Terrace", model: "m3", mood: "A bar in a jungle.",
    pics: [["m_terrace", "The bar, where everyone ends up"], ["m_glass", "The glass house, set apart for plants"]] },
];
export const whole = [["m_facade", "Proposed. White stone, planted terraces"], ["m_existing", "Before. Pink brick"], ["m_elev", "West elevation"]];

export const pieces = [
  { id: "crockery", name: "Crockery", steps: [["a_crock", "Front elevation, with brown tinted fluted glass shutters"], ["a_dining", "In the dining room"], ["a_site", "Going in"]] },
  { id: "kitchen", name: "Kitchen", steps: [["a_hob_dwg", "Hob wall, internal elevation and section"], ["a_kitchen", "The render"], ["a_kitchen_site", "Going in"]] },
  { id: "headboard", name: "Headboard", steps: [["a_head_dwg", "Front elevation, in modern walnut laminate"], ["a_head", "The render"], ["a_head_site", "Going in"]] },
];
// What each room of the house at the top opens on
export const rooms = { living: ["m_gf_living", "Living room, Maheshwari Residence"], kitchen: ["m_kitchen2", "Kitchen, Maheshwari Residence"], bedroom: ["a_bed", "Bedroom, Ajay and Ritu's apartment"], bath: ["m_bath", "Bathroom, Maheshwari Residence"], study: ["m_nook", "Reading nook, Maheshwari Residence"], stairs: ["m_foyer", "Entrance, Maheshwari Residence"], garden: ["m_glass", "Glass house, Maheshwari Residence"], roof: ["m_terrace", "Terrace bar, Maheshwari Residence"] };
export const apartment = [["a_living", "Living. Layered ceiling planes with cove lighting"], ["a_living2", "Living and entry. Timber panels and a fluted screen"], ["a_bed", "Master bedroom. Walnut headboard with lights built in"], ["a_plan", "Floor plan, 1250 sq ft"]];
export const plates = [["n_plan_g", "Ground floor"], ["n_plan_1", "First floor"], ["n_plan_2", "Second floor"]];
export const nagesh = [["n_day", "The street face, by day"], ["n_night", "And with the lights on"]];
export const arches = [["s_theatre", "Home theatre, under a winding ceiling", "Theatre"], ["s_master", "Master bedroom, with an arched niche", "Master"], ["s_bar", "Wet bar with open shelves", "Bar"], ["s_kids", "Kids' bedroom", "Kids"], ["s_kitchen", "Kitchen, with the storage hidden", "Kitchen"], ["s_art", "Artwork set into timber", "Art wall"], ["s_multi", "Multipurpose room", "Play"]];
// The six small houses: model, name, where, its pictures
export const houses = [
  ["r_maheshwari", "Maheshwari Residence", "Domlur", [["m_facade", "Maheshwari Residence, proposed"], ["m_elev", "Maheshwari Residence, west elevation"]]],
  ["r_nagesh", "Nagesh Residence", "J.P. Nagar", [["n_elev", "Nagesh Residence, front elevation"], ["n_day", "Nagesh Residence, by day"], ["n_night", "Nagesh Residence, at night"]]],
  ["r_sandeep", "Sandeep and Mounika's house", "Electronic City", [["s_ext", "Sandeep and Mounika's house, from the street"]]],
  ["r_f1", "Curved balconies", "Facade design", [["f1", "Curved balconies with planting"]]],
  ["r_f3", "Stacked terraces", "Facade design", [["f3", "Stacked terraces"]]],
  ["r_f4", "Warm cove light", "Facade design", [["f4", "Warm cove lighting, at night"]]],
];

// Oldest first, one step each: when, where, what
export const years = [
  ["2012 to 2017", "B.M.S College of Engineering, Bangalore", "Bachelor of Architecture"],
  ["2016 to 2017", "Design Café, Bangalore", "Student internship"],
  ["2017 to 2018", "Architectural Association, London", "MA, Housing and Urbanism"],
  ["2018 to 2021", "BGS School of Architecture and Planning", "Assistant professor"],
  ["2018 to 2021", "Kew Square Architects", "Principal architect and founder"],
  ["2022 to 2023", "Hexaform Design Architects, London", "Assistant architect"],
  ["2023 to 2024", "BMS College of Architecture, Basavangudi", "Visiting faculty"],
  ["2023 to 2026", "DQ Labs", "Visiting faculty"],
  ["2024 to 2026", "Buildnovate, Bangalore", "Design collaborative partner and principal architect"],
];
// model, word, what it means, and how much room it takes: left, bottom, right, top
export const does = [
  ["board", "Plans", "Space planning to working drawings", [-2.5, -1.7, 2.5, 3.1]], ["chair", "Interiors", "Furniture, joinery, every surface", [-2.5, -1.5, 2.5, 3.3]], ["swatch", "Materials", "Palettes you can touch first", [-2.5, -2.0, 2.5, 2.8]],
  ["pendant", "Light", "Layered, warm, thought through", [-2.6, -1.6, 2.4, 3.2]], ["hat", "On site", "Vendors, checks, fixes on the spot", [-2.5, -1.6, 2.5, 3.2]], ["joint", "Joinery", "Drawn to the millimetre", [-2.7, -2.0, 2.7, 3.18]],
];
// The facts of each job, from the 2026 site. Sizes, years and status are still to come from Priyanka
export const projects = {
  r_maheshwari: ["Renovation and interiors", "3 floors and a terrace"], r_sandeep: ["Architecture and interiors", "G+2 with a terrace"], r_nagesh: ["Architecture", "G+3 with a terrace"], apartment: ["Interiors", "2BHK, 1,250 sq ft"],
};
export const email = "priyankakulkarni205@gmail.com";
